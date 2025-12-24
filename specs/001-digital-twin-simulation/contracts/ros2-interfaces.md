# ROS 2 Communication Interfaces (Contracts)

This document outlines the primary ROS 2 topics and message types used for communication between Gazebo simulations, Unity visualizations, and external control nodes within the Digital Twin Simulation module. These serve as the "contracts" for data exchange.

## Topics

### 1. Robot Joint State (Output from Gazebo)

- **Purpose**: Publishes the current state of all joints of the simulated humanoid robot in Gazebo. Used by Unity for visualization and any external monitoring tools.
- **Topic Name Example**: `/joint_states`
- **Message Type**: `sensor_msgs/msg/JointState`
- **Fields**:
    - `header`: (`std_msgs/msg/Header`) Timestamp and frame_id.
    - `name`: (`string[]`) List of joint names.
    - `position`: (`float64[]`) Position of each joint.
    - `velocity`: (`float64[]`) Velocity of each joint.
    - `effort`: (`float64[]`) Effort of each joint.
- **Publisher**: Gazebo simulation (via `ros_ign_bridge` or native Gazebo ROS plugins).
- **Subscribers**: Unity visualization, external monitoring tools (e.g., RViz), control feedback loops.

### 2. Robot Pose (Output from Gazebo, optional)

- **Purpose**: Publishes the current pose (position and orientation) of a key link (e.g., base_link) of the simulated humanoid robot.
- **Topic Name Example**: `/robot_base_pose`
- **Message Type**: `geometry_msgs/msg/PoseStamped`
- **Fields**:
    - `header`: (`std_msgs/msg/Header`) Timestamp and frame_id.
    - `pose`: (`geometry_msgs/msg/Pose`) Position and orientation.
- **Publisher**: Gazebo simulation (via `ros_ign_bridge` or native Gazebo ROS plugins).
- **Subscribers**: Unity visualization, external monitoring tools.

### 3. LiDAR Sensor Data (Output from Gazebo)

- **Purpose**: Publishes 3D point cloud data from simulated LiDAR sensors attached to the robot.
- **Topic Name Example**: `/lidar/points`
- **Message Type**: `sensor_msgs/msg/PointCloud2`
- **Fields**: (Standard `PointCloud2` fields for point cloud data)
- **Publisher**: Gazebo simulation (via `ros_ign_bridge` or native Gazebo ROS plugins).
- **Subscribers**: Unity visualization, external perception nodes, RViz.

### 4. Depth Camera Data (Output from Gazebo)

- **Purpose**: Publishes depth image data and camera info from simulated depth cameras.
- **Topic Name Examples**:
    - `/depth_camera/image_raw` (Depth image)
    - `/depth_camera/camera_info` (Camera intrinsics)
- **Message Types**:
    - `sensor_msgs/msg/Image`
    - `sensor_msgs/msg/CameraInfo`
- **Publisher**: Gazebo simulation (via `ros_ign_bridge` or native Gazebo ROS plugins).
- **Subscribers**: Unity visualization, external perception nodes.

### 5. IMU Sensor Data (Output from Gazebo)

- **Purpose**: Publishes inertial measurement unit data (acceleration, angular velocity, orientation) from simulated IMU sensors.
- **Topic Name Example**: `/imu/data`
- **Message Type**: `sensor_msgs/msg/Imu`
- **Fields**: (Standard `Imu` fields for inertial data)
- **Publisher**: Gazebo simulation (via `ros_ign_bridge` or native Gazebo ROS plugins).
- **Subscribers**: Unity visualization, external control/state estimation nodes.

### 6. Joint Position Commands (Input to Gazebo)

- **Purpose**: Subscribes to commands for setting target positions for the robot's joints.
- **Topic Name Example**: `/joint_group_controller/commands` or `/joint_trajectory_controller/joint_trajectory`
- **Message Types**:
    - `std_msgs/msg/Float64MultiArray` (for simple position arrays)
    - `trajectory_msgs/msg/JointTrajectory` (for more complex trajectory execution)
- **Publisher**: External control nodes (e.g., Python scripts).
- **Subscribers**: Gazebo simulation (via `ros_ign_bridge` or controller managers).

## Services (Optional, for specific actions)

### 1. Reset Simulation (Input to Gazebo)

- **Purpose**: Allows an external entity to reset the Gazebo simulation to an initial state.
- **Service Name Example**: `/reset_simulation`
- **Service Type**: `std_srvs/srv/Empty`
- **Client**: External control/management scripts.
- **Server**: Gazebo simulation.
