# Bridging Python Agents to ROS 2 (rclpy)

A significant strength of ROS 2, especially for AI and robotics applications, lies in its ability to integrate with diverse programming environments. Python, with its rich ecosystem of AI/ML libraries, is a natural fit for developing intelligent agents that can interact with ROS 2-powered robots. The `rclpy` library is the official Python client library for ROS 2, enabling seamless communication between your Python-based AI agents and the robotic nervous system.

## Understanding `rclpy`

`rclpy` provides a Pythonic interface to the core ROS 2 functionalities, allowing you to:
-   Create ROS 2 nodes.
-   Publish messages to topics.
-   Subscribe to topics to receive messages.
-   Provide services and act as a service client.
-   Implement action clients and servers.
-   Manage the node's lifecycle.

The `rclpy` library abstracts away the complexities of DDS, allowing you to focus on the logic of your AI agent.

## Connecting AI Agents to Robot Controllers

Consider an AI agent, perhaps an LLM (Large Language Model) or a reinforcement learning algorithm, that generates high-level decisions. These decisions need to be translated into executable commands for a robot. `rclpy` serves as the bridge for this translation.

The typical workflow involves:
1.  **AI Agent generates a decision**: This could be a text command ("move forward 1 meter"), a desired state (e.g., joint angles), or a high-level action (e.g., "pick up the red cube").
2.  **Python Script (ROS 2 Node) translates the decision**: A Python ROS 2 node, using `rclpy`, receives this decision from the AI agent.
3.  **ROS 2 Node publishes/calls**: The ROS 2 node then translates this decision into appropriate ROS 2 messages (e.g., `geometry_msgs/msg/Twist` for velocity, custom messages for specific actions) and publishes them to a robot controller topic or calls a service/action.
4.  **Robot Controller executes**: A separate ROS 2 node (the robot controller) subscribes to these topics or acts as an action server, receiving the commands and executing them on the physical or simulated robot.

## Hands-on Example: LLM-driven Decisions to ROS 2 Actions

Let's illustrate how a simplified LLM-driven decision could be integrated with ROS 2. We'll create a Python ROS 2 node that "simulates" an LLM output by taking a string input, parsing it, and then publishing a corresponding ROS 2 command.

#### Create a Custom Message Type (Optional, but good practice)

For more complex commands, you might define a custom message. For simplicity, we'll use `std_msgs/msg/String` for the LLM output and `std_msgs/msg/Int32` for a simplified robot command.

#### LLM Bridge Node (`ai_bridge_node.py`)

Create a file `ai_bridge_node.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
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
```

#### Simple Robot Controller Node (`simple_controller.py`)

Create a file `simple_controller.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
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
```

#### Update `setup.py`

Add the new entry points for `llm_agent_bridge` and `simple_robot_controller` in `~/ros2_ws/src/my_python_pkg/setup.py` (under `entry_points` `console_scripts`):

```python
# ...
    entry_points={
        'console_scripts': [
            'talker = my_python_pkg.talker:main',
            'listener = my_python_pkg.listener:main',
            'add_two_ints_server = my_python_pkg.add_two_ints_server:main',
            'add_two_ints_client = my_python_pkg.add_two_ints_client:main',
            'llm_agent_bridge = my_python_pkg.llm_agent_bridge:main', # New
            'simple_robot_controller = my_python_pkg.simple_robot_controller:main', # New
        ],
    },
# ...
```

#### Build and Run

From your `~/ros2_ws` directory, rebuild the package:

```bash
colcon build --packages-select my_python_pkg
source install/setup.bash
```

Now, open two terminals.

### Terminal 1: Run the Robot Controller

```bash
ros2 run my_python_pkg simple_robot_controller
```

### Terminal 2: Run the LLM Agent Bridge (and simulate LLM input)

To simulate an LLM generating input, we can use a ROS 2 command line publisher:

```bash
# Simulate LLM output: Move Forward
ros2 topic pub --once /llm_output std_msgs/msg/String "data: 'Please move forward 1 meter'"

# Simulate LLM output: Turn Left
ros2 topic pub --once /llm_output std_msgs/msg/String "data: 'Initiate turn left maneuver'"

# Simulate LLM output: Stop
ros2 topic pub --once /llm_output std_msgs/msg/String "data: 'Robot halt operations'"
```

You should observe the `llm_agent_bridge` node translating the text commands and publishing integer commands, which are then received and interpreted by the `simple_robot_controller` node.
