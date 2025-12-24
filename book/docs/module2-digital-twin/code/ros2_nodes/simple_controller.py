import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import time

class SimpleController(Node):
    def __init__(self):
        super().__init__('simple_controller')
        self.publisher_ = self.create_publisher(Float64MultiArray, '/joint_group_controller/commands', 10)
        self.timer = self.create_timer(1.0, self.timer_callback) # Publish every 1 second
        self.get_logger().info('SimpleController node started, publishing to /joint_group_controller/commands')
        self.joint_position = 0.0
        self.direction = 1

    def timer_callback(self):
        msg = Float64MultiArray()
        # Control the 'base_to_right_arm' joint
        # Assuming our robot has one controllable joint
        self.joint_position += self.direction * 0.1 # Move by 0.1 radians
        if self.joint_position > 1.0 or self.joint_position < -1.0:
            self.direction *= -1 # Reverse direction
        
        msg.data = [self.joint_position] # Assuming a single joint
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing joint command: {self.joint_position:.2f}')

def main(args=None):
    rclpy.init(args=args)
    simple_controller = SimpleController()
    rclpy.spin(simple_controller)
    simple_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
