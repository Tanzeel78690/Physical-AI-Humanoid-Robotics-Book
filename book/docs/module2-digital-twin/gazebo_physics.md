# Physics Simulation in Gazebo

This chapter delves into the fundamentals of physics simulation using Gazebo, a powerful 3D robot simulator. Understanding how Gazebo handles physics, robot models, and environments is crucial for building accurate digital twins.

## Gazebo Fundamentals

Gazebo provides a robust physics engine to simulate robot dynamics, environmental interactions, and sensor data. Key aspects include:

-   **Physics Engines**: Gazebo supports multiple physics engines (e.g., ODE, Bullet, DART, Simbody), allowing users to choose the one best suited for their simulation needs. These engines calculate forces, collisions, and joint dynamics.
-   **Worlds**: A Gazebo "world" defines the environment, including ground planes, lighting, objects, and their physical properties. Worlds are typically defined in SDF (Simulation Description Format) files.
-   **Models**: Robots and other objects in Gazebo are represented as "models." For robots, URDF (Unified Robot Description Format) is commonly used to define their kinematic and dynamic properties.

## Unified Robot Description Format (URDF)

URDF is an XML format used in ROS to describe all aspects of a robot. It defines:

-   **Links**: The rigid bodies of the robot (e.g., base, arm segments, wheels). Each link has physical properties like mass, inertia, visual appearance, and collision geometry.
-   **Joints**: Connects two links, defining their relative motion. Joints can be revolute (rotational), prismatic (translational), fixed, and more. Each joint has limits (position, velocity, effort) and dynamics (friction, damping).
-   **Gazebo Extensions**: URDF can include `<gazebo>` tags to add Gazebo-specific properties, such as plugins for sensors, actuators, and visual enhancements.

### Example: Basic Humanoid Robot URDF Structure

Here's a simplified URDF for a humanoid robot with a base link and a single arm, demonstrating links, joints, and inertial properties:

```xml
<?xml version="1.0"?>
<robot name="humanoid_basic">
  <!-- Base Link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 0.8 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="5.0"/>
      <inertia ixx="0.5" ixy="0.0" ixz="0.0" iyy="0.5" iyz="0.0" izz="0.5"/>
    </inertial>
  </link>

  <!-- Joint between base_link and right_arm_link -->
  <joint name="base_to_right_arm" type="revolute">
    <parent link="base_link"/>
    <child link="right_arm_link"/>
    <origin xyz="0.15 -0.2 0.15" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="0.5"/>
  </joint>

  <!-- Right Arm Link -->
  <link name="right_arm_link">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
      <material name="red">
        <color rgba="0.8 0 0 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="0.5"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.01"/>
    </inertial>
  </link>
</robot>
