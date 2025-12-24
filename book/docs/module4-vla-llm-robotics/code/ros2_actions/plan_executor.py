import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from rclpy.task import Future
from geometry_msgs.msg import PoseStamped
import json
import asyncio
import threading

# Import custom action types
from robot_vla_msgs.action import NavigateToPose, PickObject, PlaceObject, DetectObject

class PlanExecutor(Node):
    def __init__(self):
        super().__init__('plan_executor')
        self.get_logger().info('PlanExecutor node has been started.')

        # Initialize Action Clients for each action type
        self._action_clients = {
            "NavigateToPose": ActionClient(self, NavigateToPose, 'navigate_to_pose'),
            "PickObject": ActionClient(self, PickObject, 'pick_object'),
            "PlaceObject": ActionClient(self, PlaceObject, 'place_object'),
            "DetectObject": ActionClient(self, DetectObject, 'detect_object'),
        }
        
        self._current_goal_handle = None
        self._current_action_type = None
        self._executor_thread = None
        self._plan_queue = asyncio.Queue()
        self._loop = asyncio.get_event_loop()


    def send_action_goal(self, action_type: str, parameters: dict):
        """
        Sends a goal to the appropriate action server based on action_type and parameters.
        """
        client = self._action_clients.get(action_type)
        if not client:
            self.get_logger().error(f"Action client for {action_type} not found!")
            return None

        # Create goal message dynamically
        goal_msg = None
        if action_type == "NavigateToPose":
            goal_msg = NavigateToPose.Goal()
            goal_msg.pose = PoseStamped()
            goal_msg.pose.header.frame_id = 'map' # Assuming map frame
            goal_msg.pose.header.stamp = self.get_clock().now().to_msg()
            goal_msg.pose.pose.position.x = float(parameters.get("x", 0.0))
            goal_msg.pose.pose.position.y = float(parameters.get("y", 0.0))
            # yaw conversion to quaternion can be added here
        elif action_type == "PickObject":
            goal_msg = PickObject.Goal()
            goal_msg.object_id = str(parameters.get("object_id", ""))
            # target_location can be added here
        elif action_type == "PlaceObject":
            goal_msg = PlaceObject.Goal()
            goal_msg.object_id = str(parameters.get("object_id", ""))
            # target_pose can be added here
        elif action_type == "DetectObject":
            goal_msg = DetectObject.Goal()
            goal_msg.object_type = str(parameters.get("object_type", ""))
        
        if goal_msg is None:
            self.get_logger().error(f"Failed to create goal message for action: {action_type}")
            return None

        self.get_logger().info(f"Waiting for action server: {action_type}")
        client.wait_for_server()
        self.get_logger().info(f"Sending goal for {action_type}: {parameters}")

        send_goal_future = client.send_goal_async(goal_msg, feedback_callback=self.feedback_callback)
        send_goal_future.add_done_callback(self.goal_response_callback)
        self._current_action_type = action_type
        return send_goal_future

    def feedback_callback(self, feedback_msg):
        self.get_logger().info(f"Received feedback for {self._current_action_type}: {feedback_msg.feedback}")

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().warn(f"Goal for {self._current_action_type} rejected.")
            self._current_goal_handle = None
            self._plan_queue.put_nowait({"status": "failed", "action": self._current_action_type})
            return

        self.get_logger().info(f"Goal for {self._current_action_type} accepted.")
        self._current_goal_handle = goal_handle
        get_result_future = goal_handle.get_result_async()
        get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result_response = future.result()
        result = result_response.result
        status = result_response.status # Check result_response.status for goal state
        
        if status == 4: # GoalStatus.SUCCEEDED
            self.get_logger().info(f"Action {self._current_action_type} succeeded: {result.success}")
            self._plan_queue.put_nowait({"status": "succeeded", "action": self._current_action_type, "result": result})
        else:
            self.get_logger().warn(f"Action {self._current_action_type} failed with status {status}: {result.message}")
            self._plan_queue.put_nowait({"status": "failed", "action": self._current_action_type, "result": result})
        
        self._current_goal_handle = None


    async def execute_plan_async(self, plan: list):
        """
        Executes a sequence of actions from a plan.
        """
        self.get_logger().info("Starting plan execution...")
        for action_data in plan:
            action_type = action_data.get("action")
            parameters = action_data.get("parameters", {})
            
            self.get_logger().info(f"Executing step: {action_type} with {parameters}")
            
            # Send the goal and wait for its completion
            send_future = self.send_action_goal(action_type, parameters)
            if send_future is None:
                self.get_logger().error(f"Failed to send goal for {action_type}. Aborting plan.")
                break

            # Wait for the action to complete (result to be put into queue)
            result = await self._plan_queue.get()
            
            if result["status"] == "failed":
                self.get_logger().error(f"Action {action_type} failed. Implementing basic error recovery...")
                # Basic error recovery: log and continue or abort
                if action_type == "PickObject":
                    self.get_logger().warn("PickObject failed. Trying to DetectObject again.")
                    # Example of simple recovery: retry detect
                    detect_future = self.send_action_goal("DetectObject", {"object_type": parameters.get("object_id")})
                    if detect_future:
                        detect_result = await self._plan_queue.get()
                        if detect_result["status"] == "succeeded":
                            self.get_logger().info("DetectObject recovery succeeded. Trying PickObject again (manual retry).")
                            # In a real system, you'd re-plan or re-evaluate
                        else:
                            self.get_logger().error("DetectObject recovery also failed. Aborting plan.")
                            break
                    else:
                        self.get_logger().error("Failed to re-send DetectObject goal. Aborting plan.")
                        break
                else:
                    self.get_logger().error("No specific recovery for this action. Aborting plan.")
                    break
            
            self.get_logger().info(f"Step {action_type} completed.")
        
        self.get_logger().info("Plan execution finished.")

    def run_executor_thread(self, plan: list):
        """
        Starts an asyncio event loop in a separate thread to run the async plan execution.
        """
        asyncio.set_event_loop(self._loop)
        self._loop.run_until_complete(self.execute_plan_async(plan))

    def execute_plan(self, plan: list):
        """
        Public method to start plan execution in a new thread.
        """
        self._executor_thread = threading.Thread(target=self.run_executor_thread, args=(plan,))
        self._executor_thread.start()

def main(args=None):
    rclpy.init(args=args)
    executor_node = PlanExecutor()
    
    # Example LLM-generated plan (for testing purposes)
    test_plan = [
        {"action": "NavigateToPose", "parameters": {"x": 2.0, "y": 0.0, "yaw": 0.0}},
        {"action": "DetectObject", "parameters": {"object_type": "red_cube"}},
        {"action": "PickObject", "parameters": {"object_id": "red_cube", "x": 2.1, "y": -0.1, "z": 0.5}},
        {"action": "NavigateToPose", "parameters": {"x": 0.0, "y": 2.0, "yaw": 1.57}},
        {"action": "PlaceObject", "parameters": {"object_id": "red_cube", "x": 0.1, "y": 2.1, "z": 0.5}}
    ]

    # Execute the plan in a separate thread
    executor_node.execute_plan(test_plan)

    rclpy.spin(executor_node) # Keep the ROS 2 node alive
    executor_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
