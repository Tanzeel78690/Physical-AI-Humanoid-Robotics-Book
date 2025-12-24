# Research for Digital Twin Simulation Module

## Decisions

### Simulation Engine Choice

- **Decision**: Gazebo
- **Rationale**: Chosen for its native integration with ROS 2, which is a core technology for robotics in this module. This simplifies the bridging of simulation and robotic software development.
- **Alternatives considered**: Alternatives were considered but rejected due to potentially complex integration with ROS 2 or lack of robust physics simulation capabilities for robotics.

### Unity Role in Simulation

- **Decision**: Visualization & Human-Robot Interaction (HRI) only.
- **Rationale**: Unity's strength in high-fidelity rendering and interactive environments is leveraged for visual feedback and user interaction, while Gazebo handles the detailed physics simulation. This separation of concerns optimizes each platform for its primary strength.
- **Alternatives considered**: Using Unity for full simulation (including physics) was considered but rejected to maintain consistency with ROS-native physics simulation in Gazebo and to avoid duplicating physics engines.

### Sensor Scope

- **Decision**: LiDAR, Depth, IMU (core sensors only).
- **Rationale**: These sensors represent fundamental modalities for robotics perception, providing a balanced approach to understanding sensor integration without overwhelming students with a full spectrum of less common sensors.
- **Alternatives considered**: A broader scope including a full sensor stack was considered but narrowed to focus on key concepts and maintain a manageable module length and complexity.

### Model Fidelity vs. Performance

- **Decision**: Balanced approach between performance and realism.
- **Rationale**: The goal is to provide a realistic simulation experience without sacrificing performance to the point where it hinders the learning process or becomes computationally prohibitive for students. This involves optimizing URDF models and Gazebo world configurations.
- **Alternatives considered**: Prioritizing extreme realism (high polygon counts, complex textures) was rejected to ensure smooth simulation and accessibility on a wider range of student hardware. Prioritizing only performance (minimalistic models) was rejected to maintain visual learning fidelity.
