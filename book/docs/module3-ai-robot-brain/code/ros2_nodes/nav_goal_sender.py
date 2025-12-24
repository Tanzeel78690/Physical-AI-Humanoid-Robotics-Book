import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped

class NavGoalSender(Node):
    def __init__(self):
        super().__init__('nav_goal_sender')
        self.publisher_ = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.get_logger().info('NavGoalSender node has been started. Publishing goals to /goal_pose.')
        self.timer = self.create_timer(1.0, self.send_goal_timer_callback)
        self.goal_sent = False

    def send_goal_timer_callback(self):
        if not self.goal_sent:
            goal_msg = PoseStamped()
            goal_msg.header.frame_id = 'map' # Nav2 operates in the map frame
            goal_msg.header.stamp = self.get_clock().now().to_msg()
            
            # Example goal: 5 meters forward from origin, no rotation
            goal_msg.pose.position.x = 5.0
            goal_msg.pose.position.y = 0.0
            goal_msg.pose.position.z = 0.0
            goal_msg.pose.orientation.x = 0.0
            goal_msg.pose.orientation.y = 0.0
            goal_msg.pose.orientation.z = 0.0
            goal_msg.pose.orientation.w = 1.0 # No rotation
            
            self.publisher_.publish(goal_msg)
            self.get_logger().info(f'Sending navigation goal: x={goal_msg.pose.position.x}, y={goal_msg.pose.position.y}')
            self.goal_sent = True
        else:
            self.get_logger().info('Goal already sent. Shutting down in 5 seconds.')
            # You might want to keep the node alive to send multiple goals or just spin indefinitely
            # For this example, we'll shut down after 5 seconds to prevent spamming
            self.timer.cancel()
            self.create_timer(5.0, rclpy.shutdown)


def main(args=None):
    rclpy.init(args=args)
    nav_goal_sender = NavGoalSender()
    rclpy.spin(nav_goal_sender)
    # The node will shut down when rclpy.shutdown() is called in the callback

if __name__ == '__main__':
    main()
