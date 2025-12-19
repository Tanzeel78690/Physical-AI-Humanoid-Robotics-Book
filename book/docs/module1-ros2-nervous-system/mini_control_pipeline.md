# Putting It All Together: A Mini-Control Pipeline

In the previous chapters, you've learned about the fundamental components of ROS 2 (Nodes, Topics, Services), how to bridge Python AI agents using `rclpy`, and how to describe a robot's physical structure with URDF. Now, it's time to integrate these concepts to build a simple, yet functional, mini-control pipeline for a humanoid robot segment.

This pipeline will demonstrate how different ROS 2 nodes can work together to control a simulated robot based on an external input (e.g., a simple command from an "AI agent").

## Pipeline Overview

Our mini-control pipeline will consist of the following elements:
1.  **Robot Model**: The `simple_humanoid_arm.urdf` you created earlier, representing a segment of a humanoid arm.
2.  **State Publisher**: A `robot_state_publisher` node that reads the URDF and publishes the robot's state to ROS 2.
3.  **Joint State Publisher**: A node that publishes joint states, allowing us to control the robot's joints.
4.  **AI Command Bridge**: The `llm_agent_bridge` node from the previous chapter, which translates high-level text commands into numerical robot commands.
5.  **Simple Controller**: The `simple_robot_controller` node, which interprets numerical commands and simulates robot actions.
6.  **RViz**: A visualization tool to observe the robot's state and movements.

The flow will be:
`AI Command (text) --(pub to /llm_output)--> llm_agent_bridge --(pub to /robot_command)--> simple_robot_controller --(controls joints)--> robot_state_publisher + RViz`

## Integrating Nodes, URDF, and Python Controller

To orchestrate these nodes and the URDF model, we'll use a **ROS 2 Launch File**. Launch files are XML or Python files that define how to start and configure multiple ROS 2 nodes and other processes (like RViz) simultaneously.

### Create a Launch File (`mini_pipeline.launch.py`)

First, ensure your `my_python_pkg` has all the executables (`talker`, `listener`, `add_two_ints_server`, `add_two_ints_client`, `llm_agent_bridge`, `simple_robot_controller`) and the `simple_humanoid.urdf` file as well as the custom service definitions.

Create a `launch` directory inside `~/ros2_ws/src/my_python_pkg/` and a file named `mini_pipeline.launch.py` inside it:

```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command

def generate_launch_description():
    # Get the share directory for your package
    pkg_share_dir = get_package_share_directory('my_python_pkg')
    
    # Path to your URDF file
    urdf_path = os.path.join(pkg_share_dir, 'urdf', 'simple_humanoid.urdf') # Assuming URDF is in a 'urdf' subfolder of share

    # Fallback if URDF is directly in pkg_share_dir (for simplicity in this example)
    if not os.path.exists(urdf_path):
        urdf_path = os.path.join(pkg_share_dir, 'simple_humanoid.urdf')

    # Declare a launch argument for RViz config file
    rviz_config_path = os.path.join(pkg_share_dir, 'rviz', 'urdf_config.rviz') # Assuming RViz config is in 'rviz' subfolder of share

    # Use Command to read URDF content into a string
    robot_description_content = Command(['xacro ', urdf_path])
    robot_description = {'robot_description': robot_description_content}

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'),

        # Robot State Publisher Node
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[robot_description, {'use_sim_time': LaunchConfiguration('use_sim_time')}],
            remappings=[('/robot_description', 'robot_description')] # Explicit remapping if needed
        ),

        # Joint State Publisher GUI Node (for manual joint control in RViz)
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen',
        ),

        # LLM Agent Bridge Node
        Node(
            package='my_python_pkg',
            executable='llm_agent_bridge',
            name='llm_agent_bridge_node',
            output='screen',
        ),

        # Simple Robot Controller Node
        Node(
            package='my_python_pkg',
            executable='simple_robot_controller',
            name='simple_robot_controller_node',
            output='screen',
        ),

        # RViz Node
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz_node',
            output='screen',
            arguments=['-d', rviz_config_path] # Use an RViz config if you have one
        )
    ])
```

**Note on URDF Path**: The launch file assumes your `simple_humanoid.urdf` is copied to the `share/my_python_pkg/urdf/` directory after `colcon build`. You might need to adjust `setup.py` to copy it, or temporarily place it in `share/my_python_pkg/` for testing. For this example, we assume it's directly accessible. A common practice is to create a `urdf` folder inside your package `share` directory and copy it there.

### Prepare `setup.py` and `package.xml`

You'll need to ensure your `setup.py` copies the URDF file and the launch file.

**Update `setup.py` in `~/ros2_ws/src/my_python_pkg/`**:

```python
from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_python_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][y|m]'))),
        (os.path.join('share', package_name, 'srv'), glob('srv/*.srv')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.urdf')), # Add this line to copy URDF
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')), # Add this line if you have an RViz config
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='you@example.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = my_python_pkg.talker:main',
            'listener = my_python_pkg.listener:main',
            'add_two_ints_server = my_python_pkg.add_two_ints_server:main',
            'add_two_ints_client = my_python_pkg.add_two_ints_client:main',
            'llm_agent_bridge = my_python_pkg.llm_agent_bridge:main',
            'simple_robot_controller = my_python_pkg.simple_robot_controller:main',
        ],
    },
)
```

You'll also need to create a `urdf` folder and `rviz` folder within `~/ros2_ws/src/my_python_pkg/` and move your `simple_humanoid.urdf` there. If you have an RViz config file, move it to the `rviz` folder.

```bash
cd ~/ros2_ws/src/my_python_pkg
mkdir urdf rviz # Create folders
mv ../../book/docs/module1-ros2-nervous-system/code/simple_humanoid.urdf urdf/
# If you have an RViz config, move it here:
# mv your_rviz_config.rviz rviz/urdf_config.rviz
```

### Build and Run the Pipeline

From your `~/ros2_ws` directory, rebuild your package after all changes:

```bash
colcon build --packages-select my_python_pkg
source install/setup.bash
```

Now, launch the pipeline:

```bash
ros2 launch my_python_pkg mini_pipeline.launch.py
```

This command should:
-   Start `robot_state_publisher` (publishing the robot model).
-   Start `joint_state_publisher_gui` (to manually move joints in RViz).
-   Start `llm_agent_bridge` (waiting for AI commands).
-   Start `simple_robot_controller` (waiting for numerical commands).
-   Start `RViz` (showing your robot model).

In RViz, you should see your `simple_humanoid_arm`. You can use the `joint_state_publisher_gui` to move the joints and see the model update.

To test the AI command part, open a **new terminal** (and remember to source `install/setup.bash`) and publish an AI command:

```bash
ros2 topic pub --once /llm_output std_msgs/msg/String "data: 'Move my arm forward'"
```

You should see messages in the `llm_agent_bridge` and `simple_robot_controller` nodes, demonstrating the flow of command.

This integrated pipeline showcases how different components in ROS 2 come together to form a functional robotic system, driven by an "AI agent."
