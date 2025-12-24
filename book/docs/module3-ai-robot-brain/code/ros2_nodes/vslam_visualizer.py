import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid
from geometry_msgs.msg import PoseWithCovarianceStamped

class VSLAMVisualizer(Node):
    def __init__(self):
        super().__init__('vslam_visualizer')
        self.get_logger().info('VSLAM Visualizer Node has been started.')

        # Subscriber for OccupancyGrid map
        self.map_subscription = self.create_subscription(
            OccupancyGrid,
            '/vslam/map', # Topic name from vslam_launch.py
            self.map_callback,
            10
        )
        self.map_subscription # prevent unused variable warning

        # Subscriber for PoseWithCovarianceStamped (robot pose)
        self.pose_subscription = self.create_subscription(
            PoseWithCovarianceStamped,
            '/vslam/robot_pose', # Topic name from vslam_launch.py
            self.pose_callback,
            10
        )
        self.pose_subscription # prevent unused variable warning

    def map_callback(self, msg):
        self.get_logger().info(f'Received Map (OccupancyGrid):')
        self.get_logger().info(f'  Resolution: {msg.info.resolution} m/pixel')
        self.get_logger().info(f'  Width: {msg.info.width}, Height: {msg.info.height}')
        self.get_logger().info(f'  Origin: x={msg.info.origin.position.x}, y={msg.info.origin.position.y}')
        # Print a small section of the data for brevity
        # self.get_logger().info(f'  Data sample (first 10 values): {msg.data[:10]}')

    def pose_callback(self, msg):
        self.get_logger().info(f'Received Robot Pose (PoseWithCovarianceStamped):')
        self.get_logger().info(f'  Frame ID: {msg.header.frame_id}')
        self.get_logger().info(f'  Position: x={msg.pose.pose.position.x:.2f}, y={msg.pose.pose.position.y:.2f}, z={msg.pose.pose.position.z:.2f}')
        self.get_logger().info(f'  Orientation: x={msg.pose.pose.orientation.x:.2f}, y={msg.pose.pose.orientation.y:.2f}, z={msg.pose.pose.orientation.z:.2f}, w={msg.pose.pose.orientation.w:.2f}')

def main(args=None):
    rclpy.init(args=args)
    vslam_visualizer = VSLAMVisualizer()
    rclpy.spin(vslam_visualizer)
    vslam_visualizer.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
