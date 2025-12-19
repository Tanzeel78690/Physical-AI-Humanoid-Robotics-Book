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
