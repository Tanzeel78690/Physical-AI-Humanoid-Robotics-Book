# VSLAM with Isaac ROS

Visual Simultaneous Localization and Mapping (VSLAM) is a crucial technique for robots to understand their environment by simultaneously building a map and localizing themselves within that map. In this chapter, we will integrate Isaac ROS's VSLAM capabilities with our Isaac Sim humanoid robot.

## 1. Adding Sensors to the Humanoid

For VSLAM, our robot needs sensors that can perceive the environment. We'll modify our `simple_humanoid.urdf` to include a stereo camera and a depth camera, mimicking common robotic perception setups.

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- ... existing URDF content ... -->

  <!-- Stereo Camera -->
  <joint name="stereo_camera_joint" type="fixed">
    <parent link="head_link"/>
    <child link="stereo_camera_link"/>
    <origin xyz="0.1 0 0.0" rpy="0 0 0"/>
  </joint>
  <link name="stereo_camera_link">
    <!-- ... camera link definition ... -->
  </link>

  <!-- Depth Camera -->
  <joint name="depth_camera_joint" type="fixed">
    <parent link="head_link"/>
    <child link="depth_camera_link"/>
    <origin xyz="0.05 0 0.05" rpy="0 0 0"/>
  </joint>
  <link name="depth_camera_link">
    <!-- ... camera link definition ... -->
  </link>

  <gazebo>
    <!-- ... existing differential drive plugin ... -->

    <!-- Gazebo Camera Plugin for Stereo -->
    <plugin filename="libgazebo_ros_camera.so" name="stereo_camera_controller">
      <!-- ... stereo camera plugin configuration ... -->
    </plugin>

    <!-- Gazebo Camera Plugin for Depth -->
    <plugin filename="libgazebo_ros_depth_camera.so" name="depth_camera_controller">
      <!-- ... depth camera plugin configuration ... -->
    </plugin>
  </gazebo>
</robot>
```
*(Note: Full URDF content is in `book/docs/module3-ai-robot-brain/code/urdf_models/simple_humanoid.urdf`)*

## 2. Publishing Sensor Data to ROS 2

The `launch_humanoid.py` script from the previous chapter needs to be updated to ensure that the sensor data from Isaac Sim's cameras is correctly published as ROS 2 topics. This involves acquiring the `omni.isaac.ros2_bridge` extension.

```python
import omni.isaac.ros2_bridge as ros2_bridge
from omni.isaac.kit import SimulationApp
# ... (rest of the script) ...

# Enable ROS 2 Bridge extension
ros2_bridge.acquire_ros2_bridge_interface()

# ... (simulation loop) ...
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/launch_humanoid.py`)*

## 3. Launching Isaac ROS VSLAM

We will create a ROS 2 launch file (`vslam_launch.py`) to start the Isaac ROS VSLAM node. This launch file configures the VSLAM node to subscribe to the sensor topics published by Isaac Sim.

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='isaac_ros_vslam',
            executable='isaac_ros_vslam',
            name='vslam',
            # ... (parameter and remapping configuration) ...
        ),
    ])
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/ros2_nodes/vslam_launch.py`)*

## 4. Visualizing VSLAM Outputs

To observe the VSLAM pipeline's output, we can implement a simple ROS 2 node (`vslam_visualizer.py`) that subscribes to the VSLAM map (`/vslam/map`) and robot pose (`/vslam/robot_pose`) topics.

```python
import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid
from geometry_msgs.msg import PoseWithCovarianceStamped

class VSLAMVisualizer(Node):
    def __init__(self):
        super().__init__('vslam_visualizer')
        # ... (subscribers and callbacks) ...

def main(args=None):
    # ... (node initialization and spinning) ...
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/ros2_nodes/vslam_visualizer.py`)*
This node is also added to our `my_robot_pkg` via `setup.py` so it can be easily run using `ros2 run`.

## Running the VSLAM Example

1.  Ensure you have completed all steps in the "Simulating Humanoids in Isaac Sim" chapter.
2.  Open three separate terminal windows.
3.  In the first terminal, launch Isaac Sim with the humanoid:
    ```bash
    cd book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/
    python launch_humanoid.py
    ```
4.  In the second terminal, source your ROS 2 environment and then launch the VSLAM pipeline:
    ```bash
    source /opt/ros/humble/setup.bash
    cd book/docs/module3-ai-robot-brain/code/ros2_nodes/
    # If building a ROS 2 workspace: colcon build --packages-select my_robot_pkg
    ros2 launch my_robot_pkg vslam_launch.py
    ```
    *(Note: Replace `my_robot_pkg` with the actual package name if different, and ensure your ROS 2 workspace is built)*
5.  In the third terminal, source your ROS 2 environment and run the VSLAM visualizer:
    ```bash
    source /opt/ros/humble/setup.bash
    ros2 run my_robot_pkg vslam_visualizer
    ```
    You should see the VSLAM visualizer printing information about the detected map and robot pose as the robot moves in Isaac Sim. For a more sophisticated visualization, you would use RViz2 (which is outside the scope of this basic example setup).

This setup establishes the foundational perception capabilities for our AI-Robot Brain.