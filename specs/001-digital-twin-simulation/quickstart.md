# Quickstart: Digital Twin Simulation Module

This quickstart guide provides the essential steps to set up your environment and run a basic digital twin simulation as introduced in Module 2.

## 1. Environment Setup

Before proceeding, ensure you have the following installed and configured:

-   **Operating System**: Ubuntu 22.04 LTS (recommended for ROS 2 Humble).
-   **ROS 2 Humble**: Follow the official ROS 2 documentation for installation.
-   **Gazebo Fortress**: This is the default Gazebo version for ROS 2 Humble. Ensure it's correctly integrated with ROS 2.
-   **Unity LTS**: Download and install a Unity Long Term Support (LTS) version (e.g., Unity 2022.x LTS).
-   **ROS-Unity Integration Package**: Install the necessary Unity packages for ROS 2 communication (e.g., `ROS-TCP-Connector`, `ROS-Unity-Scripts` if using official ROS-Unity Bridge).

## 2. Clone the Module Repository

Clone the project repository to access the example code and assets for this module:

```bash
git clone <repository_url>
cd <repository_name>/book/docs/module2-digital-twin/code
```

## 3. Build ROS 2 Workspace

Navigate to the ROS 2 workspace within the cloned repository and build it:

```bash
cd ros2_workspace/
rosdep install --from-paths src --ignore-src -r -y
colcon build
source install/setup.bash
```

## 4. Run a Basic Gazebo Simulation

Launch a Gazebo world with a humanoid robot:

```bash
ros2 launch humanoid_robot_gazebo <launch_file_name>.launch.py
```
(Replace `<launch_file_name>.launch.py` with the actual launch file provided in the module's code examples).

## 5. Launch Unity Visualization

1.  Open the Unity project located at `unity_projects/<project_name>` in the Unity Hub.
2.  Open the main simulation scene (e.g., `Assets/Scenes/MainSimulation.unity`).
3.  Ensure the ROS-Unity connection settings are correctly configured (e.g., ROS IP address).
4.  Run the Unity scene in Play Mode.

You should now see the simulated humanoid robot from Gazebo mirrored in the Unity visualization.

## 6. Verify Sensor Data (Optional)

Open a new terminal, source your ROS 2 environment, and inspect sensor topics:

```bash
source install/setup.bash
ros2 topic list
ros2 topic echo /lidar/points
```

This will show you the active ROS 2 topics and allow you to inspect the data being published by the simulated sensors.

## What's Next?

Refer to the module chapters for detailed explanations, further examples, and exercises to deepen your understanding of digital twins, Gazebo physics, Unity visualization, and sensor integration.
