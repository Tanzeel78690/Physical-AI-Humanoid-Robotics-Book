# Data Model: Digital Twin Simulation Module

## Entities

### Humanoid Robot

- **Description**: Represents the virtual humanoid robot being simulated within Gazebo. It is primarily defined by a Universal Robot Description Format (URDF) file.
- **Attributes**:
    - `name`: (String) Unique identifier for the robot.
    - `urdf_path`: (String) File path to the URDF model definition.
    - `joints`: (List of Joint) Collection of articulated parts allowing movement.
    - `links`: (List of Link) Collection of rigid bodies forming the robot's structure.
    - `sensors`: (List of Virtual Sensor) Attached virtual sensors.
- **Relationships**:
    - Has `n` `Joints`.
    - Has `n` `Links`.
    - Can have `n` `Virtual Sensors`.
    - Interacts with `Gazebo Environment`.

### Gazebo Environment

- **Description**: The simulated physical world where robots are deployed and interact. It manages physics calculations, environmental factors (gravity), and objects.
- **Attributes**:
    - `name`: (String) Unique identifier for the environment/world.
    - `world_file_path`: (String) File path to the Gazebo world definition (.world file).
    - `gravity`: (Vector3) Gravitational force acting within the environment.
    - `objects`: (List of Object) Static or dynamic objects within the world.
    - `robots`: (List of Humanoid Robot) Robots currently present in the environment.
- **Relationships**:
    - Contains `n` `Humanoid Robots`.
    - Manages `Virtual Sensors` attached to robots.
    - Publishes data via `ROS 2 Interface`.

### Unity Visualization

- **Description**: A high-fidelity graphical application responsible for rendering the state of the Gazebo simulation and enabling human interaction.
- **Attributes**:
    - `scene_name`: (String) Identifier for the Unity scene.
    - `robot_representations`: (List of VisualRobotModel) Visual models synchronized with `Humanoid Robots` in Gazebo.
    - `environmental_assets`: (List of GameObject) Visual assets representing the Gazebo environment.
- **Relationships**:
    - Subscribes to data via `ROS 2 Interface`.
    - Displays `Humanoid Robot` states.
    - Interacts with users for Human-Robot Interaction (HRI).

### Virtual Sensor

- **Description**: A simulated device attached to a `Humanoid Robot` in Gazebo, producing data streams (e.g., LiDAR, Depth, IMU).
- **Attributes**:
    - `type`: (Enum: LiDAR, Depth, IMU, etc.) The type of sensor.
    - `name`: (String) Unique identifier for the sensor on the robot.
    - `data_topic`: (String) The ROS 2 topic name where sensor data is published.
    - `parameters`: (JSON/Object) Configuration parameters specific to the sensor type (e.g., range, field of view).
- **Relationships**:
    - Belongs to a `Humanoid Robot`.
    - Publishes data via `ROS 2 Interface`.

### ROS 2 Interface

- **Description**: The communication middleware facilitating data exchange (topics, services) between Gazebo, Unity, and potentially external control systems.
- **Attributes**:
    - `topics`: (List of Topic) Named buses for continuous data streams.
    - `services`: (List of Service) Request/response communication channels.
- **Relationships**:
    - Connects `Gazebo Environment` with `Unity Visualization`.
    - Used by `Humanoid Robots` for control and by `Virtual Sensors` for data publication.
