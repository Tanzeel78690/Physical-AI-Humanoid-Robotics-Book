# Quickstart: The AI-Robot Brain (NVIDIA Isaac™)

This quickstart guide provides a minimal, end-to-end example to rapidly set up and demonstrate the core capabilities of the AI-Robot Brain module, focusing on launching Isaac Sim with a humanoid, performing VSLAM, and basic navigation using Nav2.

## Prerequisites

Ensure you have the following installed and configured:
-   NVIDIA Isaac Sim 4.x
-   Isaac ROS (including VSLAM packages)
-   ROS 2 Humble
-   Nav2 stack for ROS 2 Humble
-   (Optional) NVIDIA GPU with latest drivers

## 1. Launch Isaac Sim with a Humanoid Robot

First, launch Isaac Sim and load a humanoid robot model. This step typically involves running a Python script provided by Isaac Sim.

```bash
# Assuming Isaac Sim is installed in ~/isaac_sim
cd ~/isaac_sim/ros_ws/src/humanoid_robot_isaac_sim/scripts/
python launch_humanoid.py
```
*Expected Output*: Isaac Sim GUI should appear, displaying a humanoid robot in a simulated environment. ROS 2 topics for joint states, camera data (e.g., `/left/image_rect_color`, `/right/image_rect_color`, `/depth/image_raw`), and robot pose should be active.

## 2. Start Isaac ROS VSLAM Pipeline

With the humanoid simulating and publishing sensor data, launch the Isaac ROS VSLAM pipeline to generate a map and robot trajectory.

```bash
# Assuming Isaac ROS workspace is set up and VSLAM packages are built
source /opt/ros/humble/setup.bash
source ~/isaac_ros_ws/install/setup.bash

# Example launch command for VSLAM, adjust as per actual Isaac ROS VSLAM package
ros2 launch isaac_ros_vslam isaac_ros_vslam_isaac_sim.launch.py
```
*Expected Output*: The VSLAM node should start processing sensor data. You should see `/vslam/map` and `/vslam/robot_pose` (or similar) topics becoming active. You can visualize the map and trajectory in RViz:
```bash
rviz2 -d path/to/vslam_config.rviz
```

## 3. Initialize Nav2 and Set a Navigation Goal

Once VSLAM is providing map and pose data, initialize the Nav2 stack and send a simple navigation goal to the humanoid.

```bash
# Launch Nav2 with a pre-configured setup for the humanoid
# This often requires a custom Nav2 configuration that accounts for the humanoid's kinematics and sensor setup
ros2 launch nav2_bringup nav2_isaac_humanoid_bringup.launch.py use_sim_time:=True map:=/vslam/map
```
*Expected Output*: Nav2 nodes should start, and you should see the costmaps and robot localization in RViz.

Now, send a navigation goal:
```bash
# Example: Send a goal to (X=5.0, Y=0.0, Yaw=0.0) in the map frame
ros2 topic pub --once /goal_pose geometry_msgs/msg/PoseStamped "{header: {stamp: {sec: 0, nanosec: 0}, frame_id: map}, pose: {position: {x: 5.0, y: 0.0, z: 0.0}, orientation: {x: 0.0, y: 0.0, z: 0.0, w: 1.0}}}"
```
*Expected Output*: Nav2 should plan a path and the humanoid robot in Isaac Sim should begin to move towards the specified goal. Observe the robot's movement in Isaac Sim and the path planning in RViz.

## Troubleshooting

-   **ROS 2 topics not appearing**: Ensure Isaac Sim's ROS 2 bridge is active and publishing data correctly. Check `ros2 topic list`.
-   **VSLAM errors**: Verify sensor topics are correctly remapped to the VSLAM node's expected inputs. Check VSLAM node logs for error messages.
-   **Nav2 not planning**: Ensure Nav2 is receiving a valid map and robot pose from VSLAM. Check Nav2 logs for planner failures or warnings.
-   **Robot not moving**: Verify that Nav2 is publishing commands to `/cmd_vel` and that Isaac Sim's robot controller is subscribing to and acting upon these commands.

This quickstart demonstrates the basic integration. Further exercises will delve into detailed configurations, performance tuning, and specific use cases for perception and navigation.
