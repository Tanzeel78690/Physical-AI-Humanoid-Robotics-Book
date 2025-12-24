from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='isaac_ros_vslam',
            executable='isaac_ros_vslam',
            name='vslam',
            output='screen',
            parameters=[{
                # These are placeholder parameters. Actual parameters would depend on Isaac ROS VSLAM configuration.
                # Refer to Isaac ROS VSLAM documentation for specific parameters.
                'enable_localization_n_mapping': True,
                'republish_tfs': True,
                'map_frame': 'map',
                'odom_frame': 'odom',
                'base_frame': 'base_link',
                'publish_tf_odom_to_map': True,
                'use_sim_time': True, # Important for simulation
            }],
            remappings=[
                # Remap sensor topics from Isaac Sim
                ('left/image_rect_color', '/stereo_camera/image_raw'),
                ('left/camera_info', '/stereo_camera/camera_info'),
                ('right/image_rect_color', '/stereo_camera/image_raw'), # Assuming mono camera for simplicity here, adjust for stereo
                ('right/camera_info', '/stereo_camera/camera_info'),     # Assuming mono camera for simplicity here, adjust for stereo
                ('depth/image', '/depth_camera/image_raw'),
                ('depth/camera_info', '/depth_camera/camera_info'),
                ('odom', '/odom'), # This might come from Isaac Sim's diff_drive or elsewhere
                ('imu', '/imu'), # If IMU is added later
                ('/tf', '/tf'),
                ('/tf_static', '/tf_static'),
            ]
        ),
    ])
