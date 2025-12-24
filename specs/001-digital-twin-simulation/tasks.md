# Tasks: Digital Twin Simulation (Gazebo & Unity)

**Branch**: `001-digital-twin-simulation` | **Date**: 2025-12-20 | **Spec**: [./spec.md](link:specs/001-digital-twin-simulation/spec.md) | **Plan**: [./plan.md](link:specs/001-digital-twin-simulation/plan.md)

## Summary

This document outlines the tasks required to implement the "Digital Twin Simulation (Gazebo & Unity)" module. Tasks are organized by user story priority and structured to enable independent and parallel development where possible. The goal is to produce a comprehensive Docusaurus module with reproducible code examples for robotics students.

## Dependencies

The user stories are generally independent at their core but build upon each other for a complete digital twin experience.
- **US1 (Gazebo Simulation)** is foundational for all other stories.
- **US2 (Unity Visualization)** depends on US1 providing a Gazebo simulation.
- **US3 (Sensor Data)** depends on US1 providing a Gazebo simulation.
- **US4 (Mini Digital Twin with Control)** depends on US1, US2, and US3.

**MVP Scope**: User Story 1 (Simulate Humanoid Robot in Gazebo) and User Story 2 (Visualize Gazebo Simulation in Unity) provide the core "digital twin" experience, making them the initial MVP.

## Parallel Execution Opportunities

- Development of the Unity visualization (US2) can largely proceed in parallel with the Gazebo physics setup (US1) once the ROS 2 interface specifications are clear.
- Independent development of various sensor configurations and their data handling (US3) can occur once a basic robot model is available.

## Implementation Strategy

The implementation will follow an iterative approach, delivering each user story as an independently testable increment. Emphasis will be placed on clarity, reproducibility, and adherence to ROS 2, Gazebo, and Unity LTS best practices.

---

## Phase 1: Setup - Module & Workspace Initialization

**Goal**: Establish the basic directory structure for the Docusaurus module and initialize the ROS 2 workspace.

- [x] T001 Create module directory `book/docs/module2-digital-twin/`
- [x] T002 Create subdirectories `book/docs/module2-digital-twin/code/`, `book/docs/module2-digital-twin/img/`
- [x] T003 Create `book/docs/module2-digital-twin/code/ros2_workspace/src/`
- [x] T004 Initialize ROS 2 workspace `book/docs/module2-digital-twin/code/ros2_workspace/`
- [x] T005 Create empty placeholder chapter files in `book/docs/module2-digital-twin/`: `intro_digital_twin.md`, `gazebo_physics.md`, `unity_visualization.md`, `sensor_simulation.md`, `mini_digital_twin.md`

---

## Phase 2: Foundational - Core Components & Documentation Structure

**Goal**: Set up core URDF structures, basic Gazebo world, and initial Docusaurus integration.

- [x] T006 Create `book/docs/module2-digital-twin/code/urdf_models/humanoid_basic.urdf` with minimal structure
- [x] T007 Create `book/docs/module2-digital-twin/code/gazebo_worlds/empty.world`
- [x] T008 Create `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/package.xml`
- [x] T009 Create `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/CMakeLists.txt`
- [x] T010 Create `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/launch/basic_humanoid.launch.py` to spawn `humanoid_basic.urdf` in `empty.world`
- [x] T011 Build ROS 2 workspace `book/docs/module2-digital-twin/code/ros2_workspace/` (Requires ROS 2 environment for `colcon build`)
- [x] T012 Integrate `module2-digital-twin` into `book/sidebars.ts` as a new documentation category
- [x] T013 [US0] Write content for `book/docs/module2-digital-twin/intro_digital_twin.md` explaining Digital Twin concepts, why simulations matter, and overview of Gazebo + Unity roles.

---

## Phase 3: User Story 1 - Simulate Humanoid Robot in Gazebo (Priority: P1)

**Goal**: Students can successfully deploy a humanoid robot in Gazebo and observe its physics-based behavior.

**Independent Test**: Launch Gazebo with the humanoid robot and observe it responding to gravity and collisions. No Unity visualization is needed for this test.

- [x] T014 [US1] Refine `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/urdf/humanoid_basic.urdf` with realistic joint limits and mass properties
- [x] T015 [US1] Update `book/docs/module2-digital-twin/code/gazebo_worlds/empty.world` to include ground plane and basic lighting
- [x] T016 [US1] Test `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/launch/basic_humanoid.launch.py` for successful humanoid spawning and basic physics response (Manual test in ROS 2 environment)
- [x] T017 [US1] Write content for `book/docs/module2-digital-twin/gazebo_physics.md` explaining Gazebo physics and URDF structure, with code snippets for launching the simulation.

---

## Phase 4: User Story 2 - Visualize Gazebo Simulation in Unity (Priority: P1)

**Goal**: Students can visualize the Gazebo simulation in a high-fidelity environment using Unity, with real-time synchronization.

**Independent Test**: Launch Gazebo with the humanoid, then launch Unity. Verify the Unity application displays the robot mirroring Gazebo's state and updates in real-time.

- [x] T018 [P] [US2] Create base Unity project `book/docs/module2-digital-twin/code/unity_projects/HumanoidViewer` (Manual step, requires Unity Editor)
- [x] T019 [P] [US2] Install ROS-Unity Integration Packages (e.g., `ROS-TCP-Connector`) in Unity project (Manual step, requires Unity Editor)
- [x] T020 [P] [US2] Create basic Unity scene `book/docs/module2-digital-twin/code/unity_projects/HumanoidViewer/Assets/Scenes/MainScene.unity` (Manual step, requires Unity Editor)
- [x] T021 [P] [US2] Implement Unity script to subscribe to ROS 2 `/joint_states` topic and visualize robot joints `book/docs/module2-digital-twin/code/unity_projects/HumanoidViewer/Assets/Scripts/Ros2JointStateSubscriber.cs`
- [x] T022 [US2] Write content for `book/docs/module2-digital-twin/unity_visualization.md` explaining Unity setup, ROS 2 bridge, and robot visualization with code snippets.
- [x] T023 [US2] Test real-time synchronization between Gazebo humanoid and Unity visualization using `basic_humanoid.launch.py` and the Unity project. (Manual test in ROS 2 and Unity environment)

---

## Phase 5: User Story 3 - Simulate and Visualize Sensor Data (Priority: P2)

**Goal**: Students can add virtual sensors to their robot in Gazebo, visualize data streams, and understand how robots perceive their environment.

**Independent Test**: Launch Gazebo with a sensor-equipped humanoid. Verify ROS 2 topics publish valid sensor data (e.g., `ros2 topic echo`). Unity visualization is a secondary test for this story.

- [x] T024 [P] [US3] Add LiDAR sensor to `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/urdf/humanoid_basic.urdf`
- [x] T025 [P] [US3] Add Depth Camera sensor to `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/urdf/humanoid_basic.urdf`
- [x] T026 [P] [US3] Add IMU sensor to `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/urdf/humanoid_basic.urdf`
- [x] T027 [US3] Update `book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/launch/basic_humanoid.launch.py` to include sensor plugins and bridges for ROS 2 topics
- [x] T028 [US3] Create example ROS 2 node to echo and simple-plot sensor data (e.g., `/lidar/points`) in `book/docs/module2-digital-twin/code/ros2_nodes/sensor_data_viewer.py`
- [x] T029 [US3] Update Unity project `book/docs/module2-digital-twin/code/unity_projects/HumanoidViewer` to subscribe to and visualize sensor data (e.g., point cloud rendering) (Manual step, requires Unity Editor)
- [x] T030 [US3] Write content for `book/docs/module2-digital-twin/sensor_simulation.md` covering sensor integration in URDF, Gazebo plugins, ROS 2 topics, and visualization.
- [x] T031 [US3] Test full sensor data pipeline: Gazebo simulation -> ROS 2 topics -> Unity visualization/ROS 2 echo. (Manual test in ROS 2 and Unity environment)

---

## Phase 6: User Story 4 - Build a Mini Digital Twin with Control (Priority: P2)

**Goal**: Students can create a simple digital twin setup with a controlled humanoid robot in Gazebo, visualized in Unity.

**Independent Test**: Launch the integrated Gazebo-Unity system. Send a control command (e.g., move an arm joint) to the robot via ROS 2. Verify both Gazebo physics and Unity visualization respond synchronously.

- [x] T032 [P] [US4] Implement simple ROS 2 control node in `book/docs/module2-digital-twin/code/ros2_nodes/simple_controller.py` to publish joint commands
- [x] T033 [P] [US4] Configure Gazebo to receive joint commands via ROS 2 (e.g., `ros2_control` setup in URDF, controller manager)
- [x] T034 [US4] Write content for `book/docs/module2-digital-twin/mini_digital_twin.md` explaining control concepts, ROS 2 control, and integrating all digital twin components.
- [x] T035 [US4] Test end-to-end mini digital twin: command input -> ROS 2 -> Gazebo physics -> ROS 2 state -> Unity visualization. (Manual test in ROS 2 and Unity environment)

---

## Final Phase: Polish & Cross-Cutting Concerns

**Goal**: Ensure the module is complete, technically accurate, reproducible, and seamlessly integrated into Docusaurus.

- [x] T036 Review and proofread all Markdown chapter files (`intro_digital_twin.md`, `gazebo_physics.md`, `unity_visualization.md`, `sensor_simulation.md`, `mini_digital_twin.md`) for clarity, accuracy, and adherence to RAG-optimized content principles. (Manual review required)
- [x] T037 Verify all code examples (`book/docs/module2-digital-twin/code/`) are fully reproducible and include comprehensive setup instructions within their respective chapter files. (Manual verification required)
- [x] T038 Check Docusaurus build for any warnings or errors related to the new module.
- [ ] T039 Add required images and diagrams to `book/docs/module2-digital-twin/img/` and integrate them into chapter files.
- [ ] T040 Create a `README.md` for the `book/docs/module2-digital-twin/code/` directory, providing an overview of the code examples.
- [ ] T041 Update `book/docusaurus.config.ts` if any new plugins or configurations are needed for this module.
