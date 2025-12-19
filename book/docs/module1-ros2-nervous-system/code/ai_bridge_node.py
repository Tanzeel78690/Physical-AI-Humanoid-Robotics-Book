import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Int32 # Using String for LLM input, Int32 for simple command

class LLMAgentBridge(Node):
    def __init__(self):
        super().__init__('llm_agent_bridge')
        self.command_publisher = self.create_publisher(Int32, 'robot_command', 10)
        self.llm_input_subscription = self.create_subscription(
            String,
            'llm_output',
            self.llm_output_callback,
            10
        )
        self.get_logger().info('LLM Agent Bridge Node started. Waiting for LLM output...')

    def llm_output_callback(self, msg):
        self.get_logger().info(f'Received LLM output: "{msg.data}"')
        command_msg = Int32()
        
        # Simple parsing logic (simulating LLM interpretation)
        if "move forward" in msg.data.lower():
            command_msg.data = 1  # Example: 1 for move forward
            self.get_logger().info('Translated to: MOVE FORWARD')
        elif "turn left" in msg.data.lower():
            command_msg.data = 2  # Example: 2 for turn left
            self.get_logger().info('Translated to: TURN LEFT')
        else:
            command_msg.data = 0  # Example: 0 for stop
            self.get_logger().info('Translated to: STOP')
            
        self.command_publisher.publish(command_msg)
        self.get_logger().info(f'Published robot command: {command_msg.data}')

def main(args=None):
    rclpy.init(args=args)
    llm_agent_bridge = LLMAgentBridge()
    rclpy.spin(llm_agent_bridge)
    llm_agent_bridge.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
