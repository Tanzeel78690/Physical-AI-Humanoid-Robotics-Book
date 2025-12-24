import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command, FindExecutable # Import FindExecutable

def generate_launch_description():
    # Get the launch directory
    humanoid_robot_gazebo_dir = get_package_share_directory('humanoid_robot_gazebo')
    urdf_path = os.path.join(humanoid_robot_gazebo_dir, 'urdf', 'humanoid_basic.urdf')
    world_path = os.path.join(humanoid_robot_gazebo_dir, 'gazebo_worlds', 'empty.world')
    controllers_yaml_path = os.path.join(humanoid_robot_gazebo_dir, 'config', 'humanoid_controllers.yaml')


    # Read the URDF file
    with open(urdf_path, 'r') as infp:
        robot_description_content = infp.read()

    # Process the URDF with xacro to include ros2_control elements
    # This requires xacro to be installed: sudo apt install ros-humble-xacro
    # For simplicity, if xacro is not integrated properly, a simpler URDF might be used.
    # However, for ros2_control, xacro processing of URDF is standard.
    # For this task, we assume the URDF content is ready to be used as is, including <ros2_control>
    # If the URDF needs xacro processing, the `robot_description` parameter would need `xacro.process_file`
    # For this task, we assume the URDF provided is directly loadable.
    robot_description = ParameterValue(robot_description_content, value_type=str)


    return LaunchDescription([
        # Declare arguments
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation (Gazebo) clock if true'),
        DeclareLaunchArgument(
            'robot_name',
            default_value='humanoid_basic',
            description='Name of the robot'),
        
        # Robot State Publisher
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description,
                         'use_sim_time': LaunchConfiguration('use_sim_time')}],
            arguments=[urdf_path]
        ),

        # Joint State Publisher GUI (can be removed if using ros2_control for joint states)
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen',
        ),

        # Gazebo Launch
        ExecuteProcess(
            cmd=[FindExecutable(name='ign_gazebo'), '-s', world_path, '--verbose'],
            output='screen'
        ),
        Node(
            package='ros_ign_gazebo',
            executable='create',
            name='create_robot',
            output='screen',
            arguments=[
                '-name', LaunchConfiguration('robot_name'),
                '-x', '0', '-y', '0', '-z', '0.5',
                '-topic', '/robot_description'
            ]
        ),

        # ros2_control Controller Manager
        Node(
            package='controller_manager',
            executable='ros2_control_node',
            parameters=[{'robot_description': robot_description,
                         'use_sim_time': LaunchConfiguration('use_sim_time')},
                        controllers_yaml_path], # Load controllers config
            output={
                'stdout': 'screen',
                'stderr': 'screen',
            },
            emulate_tty=True,
            # Pass the name of the control_node, which needs to be the name of the package
            # from which the controller manager is being started.
            # Here it is 'humanoid_robot_gazebo'
            name='controller_manager'
        ),

        # Load controllers
        ExecuteProcess(
            cmd=['ros2', 'control', 'load_controller', '--set-state', 'active', 'joint_state_broadcaster'],
            output='screen'
        ),
        ExecuteProcess(
            cmd=['ros2', 'control', 'load_controller', '--set-state', 'active', 'joint_group_position_controller'],
            output='screen'
        ),
    ])
