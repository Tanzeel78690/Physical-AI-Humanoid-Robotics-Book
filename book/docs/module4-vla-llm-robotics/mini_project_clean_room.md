# Mini Project: Clean the Room

This mini-project integrates all the components of our Vision-Language-Action (VLA) pipeline into a cohesive system to perform a complex task: "Clean the Room" in a simulated environment. This end-to-end demonstration showcases how voice commands can drive intelligent robot behavior through LLM planning and ROS 2 execution.

## 1. Orchestrating the VLA Pipeline

The `vla_pipeline_orchestrator.py` script acts as the central coordinator, taking a voice command, processing it through Whisper, generating a plan with the LLM, and executing the plan via ROS 2 action clients.

```python
import rclpy
from rclpy.node import Node
# ... (imports for Whisper, LLM planning, PlanExecutor) ...

class VLAPipelineOrchestrator(Node):
    def __init__(self, llm_api_key=None, llm_model="gpt-3.5-turbo"):
        super().__init__('vla_pipeline_orchestrator')
        self.plan_generator = PlanGenerator(llm_api_key, llm_model)
        self.plan_executor = PlanExecutor()

    def start_pipeline(self, audio_path: str):
        # 1. Speech-to-Text with Whisper
        transcribed_text = speech_to_text(audio_path)
        # 2. LLM-Based Cognitive Planning
        llm_action_plan = self.plan_generator.generate_plan(transcribed_text)
        # 3. Execute Plan
        self.plan_executor.execute_plan(llm_action_plan)

def main(args=None):
    # ... (node initialization and pipeline start) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/common/vla_pipeline_orchestrator.py`)*

## 2. Mini-Project Manager

The `mini_project_manager.py` provides a high-level interface to initiate the "Clean the Room" scenario. It takes the audio command path and LLM credentials, then triggers the orchestrator.

```python
import rclpy
from rclpy.node import Node
from vla_pipeline_orchestrator import VLAPipelineOrchestrator
# ... (imports and class definition) ...

class MiniProjectManagerNode(Node):
    def __init__(self, audio_file_path: str, llm_api_key: str = None, llm_model: str = "gpt-3.5-turbo"):
        super().__init__('mini_project_manager_node')
        self.orchestrator = VLAPipelineOrchestrator(llm_api_key=llm_api_key, llm_model=llm_model)
        self.orchestrator.start_pipeline(self.audio_file_path)

def main(args=None):
    # ... (argument parsing and node spin) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/common/mini_project_manager.py`)*

## 3. Mock Perception Service

For the "Clean the Room" task, the robot might need to detect objects. We use a `mock_perception_service.py` to simulate this, providing predefined object locations.

```python
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from robot_vla_msgs.action import DetectObject
import time

class MockPerceptionService(Node):
    def __init__(self):
        super().__init__('mock_perception_service')
        self._action_server = ActionServer(self, DetectObject, 'detect_object', self.execute_callback)
        self.mock_objects = {
            "red_cube": {"pose": PoseStamped(), "detected": True},
            # ... (other objects) ...
        }
    async def execute_callback(self, goal_handle):
        # ... (mock detection logic) ...
```
*(Note: Full script content is in `book/docs/module4-vla-llm-robotics/code/ros2_actions/mock_perception_service.py`)*

## Running the "Clean the Room" Mini-Project

This mini-project involves launching several ROS 2 nodes and a simulated robot (e.g., in Isaac Sim from Module 3).

1.  **Terminal 1: Launch Isaac Sim with a robot** (e.g., from Module 3's `launch_humanoid.py` or a more complex simulation with objects).
2.  **Terminal 2: Build your ROS 2 packages** (if not already done).
    ```bash
    cd book/docs/module4-vla-llm-robotics/code/ros2_actions/
    colcon build --packages-select robot_vla_msgs
    source install/setup.bash # or your ROS 2 environment setup
    cd book/docs/module4-vla-llm-robotics/code/common/
    colcon build --packages-select mini_project_manager_pkg # (assuming manager is in a pkg)
    source install/setup.bash
    ```
3.  **Terminal 3: Start the ROS 2 Action Servers** (from `robot_vla_msgs` package).
    ```bash
    ros2 run robot_vla_msgs vla_action_servers
    ```
4.  **Terminal 4: Start the Mock Perception Service** (from `robot_vla_msgs` package).
    ```bash
    ros2 run robot_vla_msgs mock_perception_service
    ```
5.  **Terminal 5: Run the Mini-Project Manager with a voice command** (use a dummy audio file path for simulation).
    ```bash
    ros2 run robot_vla_msgs mini_project_manager "path/to/your/clean_room_command.wav" --llm_api_key YOUR_LLM_API_KEY
    ```
    Observe the robot in Isaac Sim performing actions based on the voice command and LLM plan. For a real voice command, you would record "Clean the room" into `clean_room_command.wav`.

This mini-project showcases the power of VLA, enabling robots to understand and execute complex tasks through natural language.