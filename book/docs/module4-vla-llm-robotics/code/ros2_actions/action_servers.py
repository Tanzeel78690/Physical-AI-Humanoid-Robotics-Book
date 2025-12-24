import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from geometry_msgs.msg import PoseStamped
from robot_vla_msgs.action import NavigateToPose, PickObject, PlaceObject, DetectObject
import time
import threading

class NavigateToPoseActionServer(Node):
    def __init__(self):
        super().__init__('navigate_to_pose_action_server')
        self._action_server = ActionServer(
            self,
            NavigateToPose,
            'navigate_to_pose',
            self.execute_callback
        )
        self.get_logger().info('NavigateToPose action server started.')

    async def execute_callback(self, goal_handle):
        self.get_logger().info(f'Executing NavigateToPose goal: {goal_handle.request.pose.pose.position.x}, {goal_handle.request.pose.pose.position.y}')
        
        # Simulate navigation
        feedback_msg = NavigateToPose.Feedback()
        for i in range(5):
            feedback_msg.current_pose.header.stamp = self.get_clock().now().to_msg()
            feedback_msg.current_pose.pose.position.x = goal_handle.request.pose.pose.position.x * (i+1)/5
            feedback_msg.current_pose.pose.position.y = goal_handle.request.pose.pose.position.y * (i+1)/5
            feedback_msg.distance_remaining = float(5 - (i+1)) / 5.0 # Simple linear decrease
            self.get_logger().info(f'Feedback: {feedback_msg.distance_remaining:.2f} remaining')
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1) # Simulate robot moving
        
        goal_handle.succeed()
        result = NavigateToPose.Result()
        result.success = True
        result.message = "Navigation completed successfully."
        self.get_logger().info('NavigateToPose goal succeeded.')
        return result

class PickObjectActionServer(Node):
    def __init__(self):
        super().__init__('pick_object_action_server')
        self._action_server = ActionServer(
            self,
            PickObject,
            'pick_object',
            self.execute_callback
        )
        self.get_logger().info('PickObject action server started.')

    async def execute_callback(self, goal_handle):
        self.get_logger().info(f'Executing PickObject goal: {goal_handle.request.object_id}')
        
        # Simulate picking
        feedback_msg = PickObject.Feedback()
        feedback_msg.status_message = "Approaching object"
        goal_handle.publish_feedback(feedback_msg)
        time.sleep(2)
        
        feedback_msg.status_message = "Grasping object"
        goal_handle.publish_feedback(feedback_msg)
        time.sleep(2)
        
        goal_handle.succeed()
        result = PickObject.Result()
        result.success = True
        result.message = f"Object '{goal_handle.request.object_id}' picked successfully."
        self.get_logger().info('PickObject goal succeeded.')
        return result

# Similarly, Implement PlaceObjectActionServer and DetectObjectActionServer classes

def main(args=None):
    rclpy.init(args=args)
    
    navigate_server = NavigateToPoseActionServer()
    pick_server = PickObjectActionServer()
    # place_server = PlaceObjectActionServer()
    # detect_server = DetectObjectActionServer()

    # Use a MultiThreadedExecutor to run multiple action servers concurrently
    executor = MultiThreadedExecutor()
    executor.add_node(navigate_server)
    executor.add_node(pick_server)
    # executor.add_node(place_server)
    # executor.add_node(detect_server)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        navigate_server.destroy_node()
        pick_server.destroy_node()
        # place_server.destroy_node()
        # detect_server.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
