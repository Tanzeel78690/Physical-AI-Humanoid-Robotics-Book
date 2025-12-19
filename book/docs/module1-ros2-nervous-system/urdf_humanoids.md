# Understanding URDF for Humanoid Robots

To control and simulate robots, especially complex ones like humanoids, we need a standardized way to describe their physical characteristics. In ROS, this is achieved using the **Unified Robot Description Format (URDF)**. URDF is an XML format used to describe all aspects of a robot model, including its visual, collision, and inertial properties, as well as its kinematic and dynamic structure.

## Structure of URDF

A URDF file is essentially an XML document that defines a robot as a collection of **links** (rigid bodies) connected by **joints** (which define the robot's mobility).

### `<robot>` Tag

The root element of every URDF file is the `<robot>` tag. It has a `name` attribute that uniquely identifies the robot.

```xml
<robot name="simple_humanoid_arm">
    <!-- Links and Joints go here -->
</robot>
```

### `<link>` Tag: Defining Rigid Bodies

**Links** represent the physical segments of your robot. These are the rigid bodies (e.g., torso, upper arm, forearm, hand). Each link can have:
-   **`<visual>`**: Describes how the link looks (e.g., 3D mesh file, color). This is what you see in visualization tools like RViz.
-   **`<collision>`**: Describes the link's collision properties. This is used by physics engines for contact detection.
-   **`<inertial>`**: Describes the link's mass properties (mass, center of mass, inertia matrix). This is crucial for accurate physics simulation.

```xml
<link name="shoulder_link">
    <visual>
        <geometry>
            <cylinder radius="0.05" length="0.2"/>
        </geometry>
        <material name="blue">
            <color rgba="0 0 0.8 1"/>
        </material>
    </visual>
    <collision>
        <geometry>
            <cylinder radius="0.05" length="0.2"/>
        </geometry>
    </collision>
    <inertial>
        <mass value="0.1"/>
        <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
    </inertial>
</link>
```

### `<joint>` Tag: Connecting Links and Defining Motion

**Joints** connect two links and define their relative motion. A joint connects a `parent` link to a `child` link.
-   **`name`**: Unique identifier for the joint.
-   **`type`**: Specifies the type of motion allowed. Common types include:
    -   `revolute`: Rotation around a single axis (e.g., elbow, knee). Has a limited range of motion.
    -   `continuous`: Like `revolute`, but with unlimited range (e.g., spinning wheel).
    -   `prismatic`: Linear motion along a single axis (e.g., linear actuator). Has a limited range.
    -   `fixed`: No motion allowed (rigid connection, e.g., connecting a camera to a robot's body).

```xml
<joint name="shoulder_pitch_joint" type="revolute">
    <parent link="base_link"/>
    <child link="shoulder_link"/>
    <origin xyz="0 0 0.1" rpy="0 0 0"/> <!-- Position and orientation of child relative to parent -->
    <axis xyz="0 1 0"/>                 <!-- Axis of rotation -->
    <limit lower="-1.57" upper="1.57" effort="100" velocity="0.5"/>
</joint>
```

### `<sensor>` Tag (for XACRO/SDF, not strictly URDF)

While pure URDF does not natively support a `<sensor>` tag, it's very common to use **XACRO** (XML Macros) or **SDF** (Simulation Description Format) for more complex robot descriptions, which do allow for sensors. XACRO extends URDF with macro capabilities, making it more powerful and concise. For simulation, SDF is often preferred as it can describe more than just robots (e.g., environments, lights).

For our purposes, we'll focus on the core URDF structure. When adding sensors in practice, you would typically define them as fixed links with their own visuals/collisions and then connect them to the robot's main links via fixed joints. Their data would then be published by separate ROS 2 nodes.

## Building a Simple Humanoid URDF (Arm Segment)

Let's imagine building a very simple segment of a humanoid arm. We'll define a base, a shoulder link, and an upper arm link connected by revolute joints.

```xml
<robot name="simple_humanoid_arm">

    <!-- Base Link (fixed to world for simplicity) -->
    <link name="base_link">
        <visual>
            <geometry>
                <box size="0.1 0.1 0.1"/>
            </geometry>
            <material name="grey">
                <color rgba="0.5 0.5 0.5 1"/>
            </material>
        </visual>
        <collision>
            <geometry>
                <box size="0.1 0.1 0.1"/>
            </geometry>
        </collision>
        <inertial>
            <mass value="0.5"/>
            <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
        </inertial>
    </link>

    <!-- Shoulder Link -->
    <link name="shoulder_link">
        <visual>
            <geometry>
                <cylinder radius="0.04" length="0.15"/>
            </geometry>
            <material name="blue">
                <color rgba="0 0 0.8 1"/>
            </material>
        </visual>
        <collision>
            <geometry>
                <cylinder radius="0.04" length="0.15"/>
            </geometry>
        </collision>
        <inertial>
            <mass value="0.1"/>
            <inertia ixx="0.001" ixy="0" ixz="0" iyy="0.001" iyz="0" izz="0.001"/>
        </inertial>
    </link>

    <!-- Upper Arm Link -->
    <link name="upper_arm_link">
        <visual>
            <geometry>
                <box size="0.05 0.05 0.3"/>
            </geometry>
            <origin xyz="0 0 0.15"/> <!-- Center of mass offset -->
            <material name="red">
                <color rgba="0.8 0 0 1"/>
            </material>
        </visual>
        <collision>
            <geometry>
                <box size="0.05 0.05 0.3"/>
            </geometry>
            <origin xyz="0 0 0.15"/>
        </collision>
        <inertial>
            <mass value="0.2"/>
            <origin xyz="0 0 0.15"/>
            <inertia ixx="0.005" ixy="0" ixz="0" iyy="0.005" iyz="0" izz="0.001"/>
        </inertial>
    </link>

    <!-- Shoulder Pitch Joint (connects base to shoulder) -->
    <joint name="base_to_shoulder_pitch_joint" type="revolute">
        <parent link="base_link"/>
        <child link="shoulder_link"/>
        <origin xyz="0 0 0.05" rpy="0 0 0"/> <!-- Offset from base_link, at top of box -->
        <axis xyz="0 1 0"/>
        <limit lower="-1.57" upper="1.57" effort="100" velocity="0.5"/>
    </joint>

    <!-- Elbow Roll Joint (connects shoulder to upper_arm) -->
    <joint name="shoulder_to_elbow_roll_joint" type="revolute">
        <parent link="shoulder_link"/>
        <child link="upper_arm_link"/>
        <origin xyz="0 0 0.15" rpy="0 0 0"/> <!-- Offset from shoulder_link cylinder top -->
        <axis xyz="1 0 0"/>
        <limit lower="-1.57" upper="1.57" effort="100" velocity="0.5"/>
    </joint>

</robot>
```

This URDF defines a simple robotic arm attached to a base. Each link has visual, collision, and inertial properties. Joints connect these links and define their rotational motion.

## Visualizing with RViz (Optional)

**RViz** is a 3D visualization tool for ROS. It allows you to visualize robot models (URDFs), sensor data, and other ROS information.

To visualize your URDF in RViz:

1.  **Ensure ROS 2 is sourced**:
    ```bash
    source /opt/ros/humble/setup.bash
    source ~/ros2_ws/install/setup.bash
    ```

2.  **Launch `display_urdf.launch.py` (from `urdf_tutorial` package)**:
    This launch file starts RViz and a `robot_state_publisher` node, which reads your URDF and publishes the robot's joint states.

    ```bash
    ros2 launch urdf_tutorial display_urdf.launch.py model:=<path_to_your_urdf_file>
    ```
    Replace `<path_to_your_urdf_file>` with the absolute path to your `simple_humanoid_arm.urdf` file (e.g., `~/ros2_ws/src/my_python_pkg/simple_humanoid_arm.urdf`).

3.  **In RViz**:
    -   Set the "Fixed Frame" to `base_link` (or the root link of your robot).
    -   Add a "RobotModel" display and enable it.
    -   You should see your robot model rendered in the 3D view.
    -   You can also add a "JointStatePublisher" GUI to manipulate the joints.

Understanding URDF is a critical step towards working with advanced robotics simulation and control.
