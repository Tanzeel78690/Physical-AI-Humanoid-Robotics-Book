# Data Model: Module 1: The Robotic Nervous System (ROS 2)

## Key Entities from Feature Specification

### ROS 2 Node
- **Description**: A process that performs computation, fundamental unit of ROS programs, communicates with other nodes through messages
- **Attributes**:
  - node_name: string (unique identifier for the node)
  - namespace: string (optional namespace for the node)
  - parameters: dictionary (configuration parameters)
- **Relationships**: Communicates with other nodes via topics and services
- **Validation**: Must have a unique name within its namespace

### Topic
- **Description**: A named bus over which nodes exchange messages using publisher-subscriber pattern
- **Attributes**:
  - topic_name: string (unique identifier for the topic)
  - message_type: string (type of messages published/subscribed)
  - qos_profile: object (quality of service settings)
- **Relationships**: Connects publishers and subscribers
- **Validation**: Must follow ROS naming conventions

### Service
- **Description**: A synchronous request/response communication pattern between nodes
- **Attributes**:
  - service_name: string (unique identifier for the service)
  - request_type: string (type of request message)
  - response_type: string (type of response message)
- **Relationships**: Connects service clients and servers
- **Validation**: Must follow ROS naming conventions

### URDF (Unified Robot Description Format)
- **Description**: XML format to describe robot properties including links, joints, and sensors
- **Attributes**:
  - robot_name: string (name of the robot)
  - links: array (list of links in the robot)
  - joints: array (list of joints connecting links)
  - materials: array (visual materials)
- **Relationships**: Defines the physical structure of a robot
- **Validation**: Must be valid XML and follow URDF schema

### rclpy
- **Description**: Python client library for ROS 2 that enables Python programs to interact with ROS 2 systems
- **Attributes**:
  - node_interface: object (interface for node operations)
  - executor: object (handles callbacks)
  - parameters: dictionary (node parameters)
- **Relationships**: Provides Python interface to ROS 2 middleware
- **Validation**: Must be compatible with ROS 2 Humble

### Humanoid Robot
- **Description**: A robot with a body structure similar to that of a human, typically with head, torso, arms, and legs
- **Attributes**:
  - urdf_model: string (URDF representation)
  - joint_count: integer (number of joints)
  - degrees_of_freedom: integer (total DOF)
  - sensors: array (list of sensors)
- **Relationships**: Defined by URDF, controlled by ROS 2 nodes
- **Validation**: Must follow humanoid structure principles

## Message Types for ROS 2 Communication

### JointStateMessage
- **Purpose**: Represents the state of joints in a robot
- **Fields**:
  - name: array of strings (joint names)
  - position: array of floats (joint positions)
  - velocity: array of floats (joint velocities)
  - effort: array of floats (joint efforts)

### CommandMessage
- **Purpose**: Represents commands sent to robot controllers
- **Fields**:
  - joint_names: array of strings (names of joints to control)
  - positions: array of floats (target positions)
  - velocities: array of floats (target velocities)
  - efforts: array of floats (target efforts)

### SensorDataMessage
- **Purpose**: Represents sensor data from robot
- **Fields**:
  - sensor_type: string (type of sensor)
  - values: array of floats (sensor readings)
  - timestamp: float (time of measurement)

## State Transitions for Learning Modules

### Module Progression States
1. **Not Started**: Student has not begun the module
2. **Introduction Complete**: Student completed Chapter 1
3. **Fundamentals Complete**: Student completed Chapters 1-2
4. **Integration Started**: Student began Chapter 3
5. **URDF Mastered**: Student completed Chapter 4
6. **Pipeline Complete**: Student completed Chapter 5 (module complete)

### Code Example States
1. **Conceptual**: Understanding the theory behind the code
2. **Implementation**: Writing the actual code
3. **Testing**: Running the code in simulation
4. **Integration**: Connecting with other components
5. **Validation**: Verifying correctness and performance

## Validation Rules from Requirements

### FR-013: ROS 2 Humble Compatibility
- All code examples must run on ROS 2 Humble
- Use only APIs available in ROS 2 Humble
- Validate against official ROS 2 Humble documentation

### FR-014: Consistent Terminology
- Follow official ROS 2 documentation terminology
- Maintain consistency across all chapters
- Avoid colloquial terms that might confuse students

### FR-015: Current Best Practices
- Use non-deprecated APIs
- Follow ROS 2 design patterns
- Implement proper error handling

### FR-018: Clear and Correct Explanations
- Technical accuracy validated against authoritative sources
- Concepts explained at appropriate level for target audience
- Examples demonstrate practical application