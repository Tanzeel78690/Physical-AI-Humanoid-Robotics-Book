import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import OccupancyGrid
import time

class MiniProjectManager(Node):
    def __init__(self):
        super().__init__('mini_project_manager')
        self.get_logger().info('MiniProjectManager node has been started.')

        self.goal_publisher = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.map_subscriber = self.create_subscription(OccupancyGrid, '/vslam/map', self.map_callback, 10)
        
        self.map_received = False
        self.current_goal_idx = 0
        self.goals = [
            {'x': 5.0, 'y': 0.0, 'yaw': 0.0},
            {'x': 5.0, 'y': 5.0, 'yaw': 1.57},
            {'x': 0.0, 'y': 5.0, 'yaw': 3.14}
        ]

        self.timer = self.create_timer(2.0, self.main_loop_callback)
        self.get_logger().info('Waiting for map data from VSLAM...')

    def map_callback(self, msg):
        if not self.map_received:
            self.get_logger().info('Map received from VSLAM. Starting navigation workflow.')
            self.map_received = True
            # Optional: Add logic to save map or confirm its quality
        
    def send_goal(self, x, y, yaw):
        goal_msg = PoseStamped()
        goal_msg.header.frame_id = 'map'
        goal_msg.header.stamp = self.get_clock().now().to_msg()
        goal_msg.pose.position.x = x
        goal_msg.pose.position.y = y
        # Quaternion from yaw (simplified for 2D navigation)
        goal_msg.pose.orientation.z = np.sin(yaw / 2.0)
        goal_msg.pose.orientation.w = np.cos(yaw / 2.0)
        
        self.goal_publisher.publish(goal_msg)
        self.get_logger().info(f'Sent goal {self.current_goal_idx+1}/{len(self.goals)}: x={x}, y={y}, yaw={yaw}')

    def main_loop_callback(self):
        if self.map_received and self.current_goal_idx < len(self.goals):
            # In a real scenario, you would check if the previous goal is reached
            # For this simple example, we send goals sequentially after a delay
            goal = self.goals[self.current_goal_idx]
            self.send_goal(goal['x'], goal['y'], goal['yaw'])
            self.current_goal_idx += 1
        elif self.current_goal_idx >= len(self.goals):
            self.get_logger().info('All goals sent. Mini-project manager finished.')
            self.timer.cancel()
            # rclpy.shutdown() # Don't shut down here if other nodes are running

def main(args=None):
    rclpy.init(args=args)
    manager = MiniProjectManager()
    rclpy.spin(manager)
    manager.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    # This might require numpy
    try:
        import numpy as np
    except ImportError:
        print("NumPy not found. Please install it: pip install numpy")
        exit()
    main()
