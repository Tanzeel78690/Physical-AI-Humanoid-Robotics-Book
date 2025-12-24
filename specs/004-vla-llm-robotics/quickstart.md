# Quickstart: The AI-Robot Brain: Vision-Language-Action (VLA)

This quickstart guide provides a minimal, end-to-end example to rapidly set up and demonstrate the core capabilities of the Vision-Language-Action (VLA) module, focusing on a voice command leading to a simple robot action in simulation.

## Prerequisites

Ensure you have the following installed and configured:
-   OpenAI Whisper (e.g., `pip install openai-whisper`)
-   Access to an LLM API (e.g., OpenAI, with API key configured)
-   ROS 2 Humble
-   A simulation environment capable of executing basic ROS 2 robot actions (e.g., an existing Isaac Sim setup from previous modules, or a simple Gazebo environment).
-   Python 3.x

## 1. Voice-to-Text with Whisper

First, we'll use Whisper to transcribe a voice command into text.

```bash
# Example: Record audio from microphone and transcribe
# You might need to install PyAudio for microphone access: pip install PyAudio
# Or, use a pre-recorded audio file.
whisper "path/to/your/audio.wav" --model tiny.en
```
*Expected Output*: The console will display the transcribed text, e.g., "Robot move forward."

## 2. LLM-Based Plan Generation (Conceptual)

This step is conceptual as it depends on your LLM API and specific prompt engineering. The goal is to send the transcribed text to an LLM and receive a ROS 2 action plan.

```python
# Conceptual Python script
import openai # or similar LLM client
# Assume transcribed_text = "Robot move forward"

llm_prompt = f"""
You are a robot controller. Translate the following natural language command into a ROS 2 action plan.
The robot has actions: "navigate_to_pose(x, y, yaw)", "move_forward(distance)", "turn_degrees(degrees)".
Command: "{transcribed_text}"
Generate a JSON list of actions.
"""

response = openai.Completion.create(
  model="text-davinci-003", # Example model
  prompt=llm_prompt,
  max_tokens=150
)

# Parse response.text to get action plan
# Example output: [{"action": "move_forward", "distance": 1.0}]
```
*Expected Output*: A structured plan, likely in JSON format, containing a sequence of ROS 2 actions (e.g., `[{"action": "move_forward", "distance": 1.0}]`).

## 3. Executing a Simple ROS 2 Action

We will simulate the execution of a single ROS 2 action from the LLM-generated plan. For this quickstart, we'll use a simple `MoveForward` action.

### Define the ROS 2 Action

First, create a custom ROS 2 action definition (`MoveForward.action`) in a new ROS 2 package.

```
# MoveForward.action
# Goal
float32 distance
---
# Result
bool success
float32 traveled_distance
---
# Feedback
float32 current_distance
```

### Implement the ROS 2 Action Server

A ROS 2 node will act as an action server that receives `MoveForward` goals and simulates robot movement.

```python
# Minimal Python Action Server (Conceptual)
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from your_robot_msgs.action import MoveForward # Custom action type

class MoveForwardActionServer(Node):
    def __init__(self):
        super().__init__('move_forward_action_server')
        self._action_server = ActionServer(
            self,
            MoveForward,
            'move_forward',
            self.execute_callback)
        self.get_logger().info('MoveForward action server started.')

    async def execute_callback(self, goal_handle):
        self.get_logger().info('Executing goal: {0}'.format(goal_handle.request.distance))
        # Simulate movement
        feedback_msg = MoveForward.Feedback()
        for i in range(int(goal_handle.request.distance * 10)): # Simulate 10 steps per meter
            feedback_msg.current_distance = float(i) / 10.0
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.1) # Simulate time taken
        
        goal_handle.succeed()
        result = MoveForward.Result()
        result.success = True
        result.traveled_distance = goal_handle.request.distance
        return result

def main(args=None):
    rclpy.init(args=args)
    action_server = MoveForwardActionServer()
    rclpy.spin(action_server)
    rclpy.shutdown()
```

### Implement a Python Agent to Call the Action

This agent simulates the Python agent from the VLA pipeline, sending a goal to our `MoveForward` action server.

```python
# Minimal Python Action Client (Conceptual)
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from your_robot_msgs.action import MoveForward # Custom action type

class MoveForwardActionClient(Node):
    def __init__(self):
        super().__init__('move_forward_action_client')
        self._action_client = ActionClient(self, MoveForward, 'move_forward')

    def send_goal(self, distance):
        goal_msg = MoveForward.Goal()
        goal_msg.distance = distance
        self._action_client.wait_for_server()
        self._send_goal_future = self._action_client.send_goal_async(goal_msg)
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return
        self.get_logger().info('Goal accepted :)')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.success}, traveled: {result.traveled_distance}m')
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    action_client = MoveForwardActionClient()
    action_client.send_goal(1.0) # Move 1 meter
    rclpy.spin(action_client)
```

## Running the Quickstart Example

1.  **Terminal 1: Start the ROS 2 Action Server**
    ```bash
    # Assuming your custom action package 'your_robot_msgs' and node 'move_forward_action_server' are built
    source /opt/ros/humble/setup.bash
    ros2 run your_robot_msgs move_forward_action_server
    ```
2.  **Terminal 2: Start the ROS 2 Action Client (Python Agent)**
    ```bash
    source /opt/ros/humble/setup.bash
    ros2 run your_robot_msgs move_forward_action_client
    ```
    You should see the client sending a goal, the server processing it (with feedback), and finally a result being reported. This simulates the execution of an LLM-generated plan.

This quickstart provides a glimpse into the VLA pipeline. Further development will involve integrating Whisper, the LLM, and connecting these actions to a simulated robot.