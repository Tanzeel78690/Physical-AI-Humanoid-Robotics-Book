# Research: Module 1: The Robotic Nervous System (ROS 2)

## Decision: ROS 2 Humble APIs and packages to use

**Rationale**: ROS 2 Humble Hawksbill is the latest Long-Term Support (LTS) distribution as of 2023, providing stability and long-term support essential for educational content. It includes mature implementations of core ROS 2 concepts needed for the module.

**Alternatives considered**:
- Rolling Ridley (cutting-edge but unstable)
- Galactic Geochelone (older LTS but lacks newer features)
- Foxy Fitzroy (older LTS with limited support)

**Selected packages**:
- rclpy (Python client library)
- std_msgs (standard message types)
- sensor_msgs (sensor data messages)
- geometry_msgs (geometry-related messages)
- ros2launch (launch system)
- rviz2 (visualization tool)

## Decision: rclpy design pattern for Python agent → controller bridge

**Rationale**: The publisher-subscriber pattern with service calls provides a clean separation between AI decision-making components and robot control systems. Using node composition allows for modular design where Python agents can be developed independently and integrated with ROS 2 controllers.

**Pattern**: Create a bridge node that:
1. Subscribes to AI agent decisions
2. Transforms decisions to ROS 2 messages
3. Publishes commands to robot controllers
4. Provides services for synchronous control when needed

**Alternatives considered**:
- Direct integration (tight coupling)
- Action-based interface (more complex for beginners)
- Shared memory (platform-dependent)

## Decision: Depth vs. breadth of ROS 2 concepts for beginners

**Rationale**: Focusing on core concepts (nodes, topics, services, rclpy, URDF) provides a solid foundation without overwhelming beginners. Advanced topics like actions, lifecycle nodes, and parameters are deferred to later modules as specified in requirements.

**Scope**:
- Core: nodes, topics, services, publishers, subscribers
- Intermediate: launch files, parameters, rclpy
- Out of scope: actions, lifecycle nodes, composition (per requirements)

**Alternatives considered**:
- Comprehensive coverage (overwhelming for beginners)
- Minimal coverage (insufficient for practical application)

## Decision: URDF complexity level for humanoid examples

**Rationale**: Simple humanoid models with basic joints (revolute/prismatic) and essential sensors provide a clear learning path. Starting with minimal models allows students to understand fundamental concepts before adding complexity.

**Complexity level**:
- Basic humanoid with 2 arms, 2 legs, head, torso
- Essential joints only (no complex mimics or transmissions)
- Basic visual/collision properties
- Simple sensor definitions (IMU, joint states)

**Alternatives considered**:
- Full humanoid complexity (overwhelming for beginners)
- Simple geometric shapes (insufficient for humanoid learning)

## Decision: Code organization and naming conventions

**Rationale**: Following ROS 2 community standards and Python PEP 8 ensures consistency and readability. Using descriptive names helps students understand the purpose of each component.

**Conventions**:
- Package names: lowercase with underscores (e.g., `humanoid_control`)
- Node names: descriptive with underscores (e.g., `python_agent_bridge`)
- Topic names: descriptive with forward slashes (e.g., `/joint_commands`)
- Python files: snake_case (e.g., `agent_controller.py`)
- Classes: CamelCase (e.g., `PythonAgentBridge`)

**Alternatives considered**:
- Mixed conventions (inconsistent)
- Abbreviated names (less clear for beginners)

## Architecture Sketch: Module-level design

```
[Python AI Agent]
        |
        | (decisions, commands)
        v
[Python Agent Bridge Node]
        |
        | (ROS 2 messages)
        v
[ROS 2 Communication Layer]
        |
        |-------------------------
        |                       |
[Robot Controller Nodes]    [RViz Visualization]
        |                       |
        | (robot state)         | (robot model)
        v                       v
[Hardware/Robot Simulator]  [URDF Model]
```

## Chapter Structure for Module 1

### Chapter 1: Introduction to ROS 2 as the Robotic Nervous System
- Why humanoid robots require middleware
- ROS 2 architecture overview (DDS, Nodes, Executors)
- Comparison with other robotics frameworks

### Chapter 2: ROS 2 Nodes, Topics, and Services
- Creating, running, and managing nodes
- Publisher–subscriber patterns
- Services vs. actions (introduction)
- Hands-on examples in Python

### Chapter 3: Bridging Python Agents to ROS 2 (rclpy)
- Using rclpy to connect AI agents to robot controllers
- Writing basic control loops
- Integrating LLM-driven decisions with ROS 2 actions

### Chapter 4: Understanding URDF for Humanoid Robots
- Structure of URDF
- Links, joints, sensors
- Building a simple humanoid URDF
- Visualizing with RViz

### Chapter 5: Putting It All Together: A Mini-Control Pipeline
- Node graph + URDF + Python controller + simulation
- Simple humanoid movement demo

## Research: Testing Strategy

### All ROS 2 nodes launch without errors
- Use ros2launch testing framework
- Validate launch file syntax
- Test node initialization

### Topics and services communicate correctly
- Integration tests with mock publishers/subscribers
- Service call validation
- Message type verification

### Python (rclpy) examples execute successfully
- Unit tests for Python modules
- Integration tests with ROS 2 system
- Error handling validation

### URDF loads correctly in RViz/Gazebo
- URDF validation tools (check_urdf)
- RViz configuration testing
- Visual representation verification

### Code and explanations remain beginner-friendly
- Peer review by target audience
- Iterative feedback process
- Complexity assessment