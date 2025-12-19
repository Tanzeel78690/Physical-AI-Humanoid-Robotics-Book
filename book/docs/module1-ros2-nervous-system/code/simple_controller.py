import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32 # Receiving Int32 commands

class SimpleRobotController(Node):
    def __init__(self):
        super().__init__('simple_robot_controller')
        self.command_subscription = self.create_subscription(
            Int32,
            'robot_command',
            self.command_callback,
            10
        )
        self.get_logger().info('Simple Robot Controller Node started. Waiting for commands...')

    def command_callback(self, msg):
        self.get_logger().info(f'Received command: {msg.data}')
        if msg.data == 1:
            self.get_logger().info('Robot Action: Moving Forward')
        elif msg.data == 2:
            self.get_logger().info('Robot Action: Turning Left')
        else:
            self.get_logger().info('Robot Action: Stopping')

def main(args=None):
    rclpy.init(args=args)
    simple_robot_controller = SimpleRobotController()
    rclpy.spin(simple_robot_controller)
    simple_robot_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
