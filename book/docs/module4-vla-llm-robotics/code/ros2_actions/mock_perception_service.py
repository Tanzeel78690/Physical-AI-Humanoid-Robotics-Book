import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from geometry_msgs.msg import PoseStamped, Point
from sensor_msgs.msg import PointCloud2 # For detecting objects
from std_msgs.msg import String
from robot_vla_msgs.action import DetectObject
import threading
import time

class MockPerceptionService(Node):
    def __init__(self):
        super().__init__('mock_perception_service')
        self.get_logger().info('MockPerceptionService node has been started.')

        # Predefined mock objects in the environment
        self.mock_objects = {
            "red_cube": {"pose": PoseStamped(), "detected": True},
            "blue_sphere": {"pose": PoseStamped(), "detected": False},
        }
        self.mock_objects["red_cube"]["pose"].header.frame_id = "map"
        self.mock_objects["red_cube"]["pose"].pose.position.x = 2.5
        self.mock_objects["red_cube"]["pose"].pose.position.y = -0.5
        self.mock_objects["red_cube"]["pose"].pose.position.z = 0.25 # On the floor

        self._action_server = ActionServer(
            self,
            DetectObject,
            'detect_object',
            self.execute_callback
        )
        self.get_logger().info('DetectObject action server for mock perception started.')

    async def execute_callback(self, goal_handle):
        object_type = goal_handle.request.object_type
        self.get_logger().info(f'Executing DetectObject goal: {object_type}')

        feedback_msg = DetectObject.Feedback()
        feedback_msg.status_message = f"Scanning for {object_type}..."
        goal_handle.publish_feedback(feedback_msg)
        time.sleep(2) # Simulate scanning time

        result = DetectObject.Result()
        if object_type in self.mock_objects and self.mock_objects[object_type]["detected"]:
            self.get_logger().info(f"Found {object_type}!")
            result.success = True
            result.message = f"Object '{object_type}' detected."
            result.object_pose = self.mock_objects[object_type]["pose"]
            # Mock PointCloud2 data (empty for simplicity)
            result.object_cloud = PointCloud2() 
        else:
            self.get_logger().warn(f"Object '{object_type}' not found in mock environment.")
            result.success = False
            result.message = f"Object '{object_type}' not detected."
        
        goal_handle.succeed()
        return result

def main(args=None):
    rclpy.init(args=args)
    mock_perception_service = MockPerceptionService()
    rclpy.spin(mock_perception_service)
    mock_perception_service.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
