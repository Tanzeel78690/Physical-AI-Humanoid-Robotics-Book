from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Get the launch directory
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    my_robot_pkg_dir = get_package_share_directory('my_robot_pkg') # Assuming my_robot_pkg is installed in ROS 2

    # Path to our custom Nav2 parameters
    nav2_params_path = PathJoinSubstitution([
        my_robot_pkg_dir,
        'nav2_config',
        'humanoid_nav2.yaml'
    ])
    
    # Arguments
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    autostart = LaunchConfiguration('autostart', default='true')
    map_subscribe_topic = LaunchConfiguration('map_subscribe_topic', default='/vslam/map')

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation (Gazebo) clock if true'),
        DeclareLaunchArgument(
            'autostart',
            default_value='true',
            description='Automatically startup the nav2 stack'),
        DeclareLaunchArgument(
            'map_subscribe_topic',
            default_value='/vslam/map',
            description='Topic for VSLAM map output'),

        # Nav2 launch file from nav2_bringup
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(PathJoinSubstitution([nav2_bringup_dir, 'launch', 'bringup_launch.py'])),
            launch_arguments={
                'map': '', # We are not loading a static map file
                'use_sim_time': use_sim_time,
                'autostart': autostart,
                'params_file': nav2_params_path,
                'slam': 'False', # SLAM is handled by VSLAM, not Nav2
                'use_composition': 'True', # Use composition for efficiency
                'container_name': 'nav2_container'
            }.items(),
        ),

        # Optionally, launch a transform broadcaster if needed for VSLAM to Nav2 integration
        # This might be handled by Isaac Sim or VSLAM itself, but can be useful for debugging
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='map_to_odom_broadcaster',
            output='screen',
            arguments=['0', '0', '0', '0', '0', '0', 'map', 'odom'], # Placeholder, actual transform would come from VSLAM
            condition=LaunchConfiguration('use_sim_time') # Only if use_sim_time is true
        )
    ])
