# Research: Module 1: The Robotic Nervous System (ROS 2)

**Feature Branch**: `001-ros2-nervous-system`
**Created**: 2025-12-19

## Key Decisions and Rationale

This document consolidates the key research and architectural decisions made for Module 1, ensuring alignment with project principles and constraints.

### ROS 2 Distribution
- **Decision**: ROS 2 Humble.
- **Rationale**: Chosen for its long-term support (LTS), stability, and broad community adoption. This aligns with the "Reproducible Code" principle by minimizing compatibility issues for students.
- **Alternatives Considered**: Newer releases (e.g., Iron, Jazzy) were evaluated but deemed less suitable for a foundational educational module due to potential for rapid changes and reduced ecosystem maturity.

### Language Choice for Code Examples
- **Decision**: Python (rclpy).
- **Rationale**: Python offers an accessible entry point for beginner-intermediate students, allowing them to focus on ROS 2 concepts rather than complex C++ syntax. Furthermore, `rclpy` facilitates easier integration with AI/LLM components, directly supporting the broader goal of bridging AI with robotics. This aligns with the "Clear and Practical Explanations" principle.
- **Alternatives Considered**: C++ (rclcpp) was considered for performance-critical applications but deferred to later, more advanced modules if needed.

### ROS 2 Communication Primitives Scope
- **Decision**: Focus on core concepts of Topics and Services for detailed explanations and hands-on examples. Introduce Actions as a high-level communication mechanism for integrating LLM-driven decisions.
- **Rationale**: This approach limits complexity for beginners, ensuring a solid understanding of fundamental communication types. Introducing Actions in the context of AI integration provides practical relevance without overwhelming the student with advanced control theory.
- **Alternatives Considered**: Covering all advanced aspects of Actions, as well as Lifecycle Nodes and other complex primitives, was deemed beyond the scope of an introductory module and would detract from clarity.

### URDF Complexity for Humanoid Model
- **Decision**: Utilize a minimal humanoid robot model.
- **Rationale**: Simplifying the URDF allows students to grasp the core concepts of links, joints, and sensors without getting bogged down in intricate kinematic chains or complex collision geometries. The focus remains on understanding structure representation rather than advanced robot design. This aligns with the "Clear and Practical Explanations" principle.
- **Alternatives Considered**: Developing a highly detailed or full kinematic chain for a humanoid was considered too advanced and time-consuming for an introductory chapter.

### Book Structure and Content Flow
- **Decision**: Concept-first approach with immediate practical lab reinforcement.
- **Rationale**: Providing a theoretical foundation before practical application enhances comprehension and builds confidence. Each concept introduced will be immediately followed by hands-on exercises to solidify understanding, aligning with the "Clear and Practical Explanations" and "Reproducible Code" principles.
- **Alternatives Considered**: A purely lab-first approach might leave students without adequate conceptual grounding, while a theory-heavy approach risks disengaging learners.

## Research Sources

- Official ROS 2 Humble Documentation: [Link to ROS 2 Humble Docs]
- ROS Enhancement Proposals (REPs) relevant to core middleware and `rclpy`.
- Community tutorials and best practices from reputable ROS 2 sources.
