# Mini-Project: Integrated Vision and Navigation

This mini-project brings together all the concepts and components we've developed throughout Module 3: simulating the humanoid in Isaac Sim, performing VSLAM with Isaac ROS, and navigating autonomously with Nav2. The goal is to demonstrate an end-to-end AI-Robot Brain system where the robot maps an unknown environment and then navigates to predefined goal locations.

## 1. Orchestrating Components

To seamlessly launch all necessary components (Isaac Sim, VSLAM, Nav2), we use an overarching ROS 2 launch file (`vision_nav_mini_project.launch.py`). This centralizes the startup process and ensures proper communication.

```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
# ... (imports) ...

def generate_launch_description():
    # ... (VSLAM and Nav2 launch inclusions) ...
    return LaunchDescription([
        # Include VSLAM
        # ...
        # Include Nav2
        # ...
    ])
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/ros2_nodes/my_robot_pkg/launch/vision_nav_mini_project.launch.py`)*

Important considerations:
-   **Isaac Sim Launch**: For a complete integrated launch, the `launch_humanoid.py` script for Isaac Sim needs to be run. In some setups, this can be integrated into a ROS 2 launch, or run as a separate Python process. For simplicity, we assume it's started independently before launching the ROS 2 components.
-   **Topic Remapping**: Ensure all sensor and command topics are correctly remapped between Isaac Sim, VSLAM, and Nav2 as defined in previous chapters.

## 2. Managing the Workflow

A high-level Python script (`mini_project_manager.py`) orchestrates the overall mini-project workflow. This script can initiate mapping, wait for map stability, and then send a sequence of navigation goals to the Nav2 stack.

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from nav_msgs.msg import OccupancyGrid
# ... (imports) ...

class MiniProjectManager(Node):
    def __init__(self):
        super().__init__('mini_project_manager')
        # ... (publisher, subscriber, goal list) ...

    def map_callback(self, msg):
        # ... (logic to confirm map received/stable) ...

    def send_goal(self, x, y, yaw):
        # ... (goal publishing logic) ...

    def main_loop_callback(self):
        if self.map_received and self.current_goal_idx < len(self.goals):
            # Send sequential goals
            # ...
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/ros2_nodes/mini_project_manager.py`)*

The `mini_project_manager.py` acts as the "brain" of the mini-project, guiding the robot through its tasks.

## Running the Mini-Project

1.  **Terminal 1: Launch Isaac Sim with the humanoid and Nav2 interface:**
    ```bash
    cd book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/
    python launch_humanoid.py
    ```
2.  **Terminal 2: Source ROS 2 environment and launch the integrated VSLAM-Nav2 stack:**
    ```bash
    source /opt/ros/humble/setup.bash
    cd book/docs/module3-ai-robot-brain/code/ros2_nodes/
    # Ensure my_robot_pkg is built (colcon build)
    ros2 launch my_robot_pkg vision_nav_mini_project.launch.py
    ```
3.  **Terminal 3: Source ROS 2 environment and run the Mini-Project Manager:**
    ```bash
    source /opt/ros/humble/setup.bash
    ros2 run my_robot_pkg mini_project_manager
    ```
    Observe the robot in Isaac Sim. It should begin by exploring (allowing VSLAM to build a map) and then, once a map is established, start navigating to the predefined goals set in `mini_project_manager.py`.

This mini-project provides a complete demonstration of the AI-Robot Brain capabilities, integrating simulation, perception, and navigation into a cohesive autonomous system.