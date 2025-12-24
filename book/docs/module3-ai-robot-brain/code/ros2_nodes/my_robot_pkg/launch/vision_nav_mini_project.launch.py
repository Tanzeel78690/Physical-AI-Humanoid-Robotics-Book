from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    my_robot_pkg_dir = get_package_share_directory('my_robot_pkg')

    # Launch file for Isaac Sim (launch_humanoid.py is a Python script, not a ROS launch file directly)
    # We will assume `launch_humanoid.py` is run separately or adapted to be launched via an external tool/script.
    # For a purely ROS 2 launch, we would typically have a dedicated ROS 2 launch file for the Isaac Sim side.
    # Here, we will assume `launch_humanoid.py` starts the Isaac Sim environment and the ROS 2 bridge.

    # VSLAM launch file
    vslam_launch_file = PathJoinSubstitution([
        my_robot_pkg_dir,
        'launch', # Assuming vslam_launch.py is moved to a 'launch' directory within my_robot_pkg
        'vslam_launch.py'
    ])

    # Nav2 launch file
    nav2_humanoid_launch_file = PathJoinSubstitution([
        my_robot_pkg_dir,
        'launch', # Assuming nav2_humanoid_launch.py is moved to a 'launch' directory within my_robot_pkg
        'nav2_humanoid_launch.py'
    ])
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')

    return LaunchDescription([
        # Isaac Sim needs to be launched externally for this setup.
        # Alternatively, if Isaac Sim had a pure ROS2 launch mechanism, it would be here.
        # Include VSLAM
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(vslam_launch_file),
            launch_arguments={'use_sim_time': use_sim_time}.items(),
        ),
        # Include Nav2
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(nav2_humanoid_launch_file),
            launch_arguments={'use_sim_time': use_sim_time}.items(),
        ),
        # You might also want to launch rviz2 here for visualization
        # Node(
        #     package='rviz2',
        #     executable='rviz2',
        #     name='rviz2',
        #     arguments=['-d', PathJoinSubstitution([my_robot_pkg_dir, 'rviz', 'mini_project.rviz'])],
        #     output='screen'
        # )
    ])
