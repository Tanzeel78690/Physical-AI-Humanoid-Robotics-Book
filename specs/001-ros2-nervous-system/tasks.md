# Tasks: Module 1: The Robotic Nervous System (ROS 2)

**Input**: Design documents from `specs/001-ros2-nervous-system/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, quickstart.md

**Tests**: This feature implicitly includes testing as part of content and code validation (SC-001, SC-003, SC-004).

## Format: `[ID] [P?] [Story] Description`

## Path Conventions

- Code examples for chapters will be located under `book/docs/module1-ros2-nervous-system/code/`
- Markdown content for chapters will be located under `book/docs/module1-ros2-nervous-system/`
- The top-level `book/` directory assumes a Docusaurus project structure in the repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure for Module 1.

- [X] T001 Create Docusaurus content directory for Module 1 at `book/docs/module1-ros2-nervous-system/`
- [X] T002 Create code examples directory for Module 1 at `book/docs/module1-ros2-nervous-system/code/`
- [X] T003 [P] Set up base ROS 2 package structure for example code within `book/docs/module1-ros2-nervous-system/code/`
- [X] T004 [P] Document the development environment setup and prerequisites as detailed in `specs/001-ros2-nervous-system/quickstart.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and content scaffolding that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T005 Define Docusaurus sidebar configuration for `book/docs/module1-ros2-nervous-system/` chapters in `book/sidebars.js`
- [X] T006 Create empty Markdown chapter files for:
    - `book/docs/module1-ros2-nervous-system/intro_ros2.md`
    - `book/docs/module1-ros2-nervous-system/ros2_architecture.md`
    - `book/docs/module1-ros2-nervous-system/nodes_topics_services.md`
    - `book/docs/module1-ros2-nervous-system/python_rclpy_bridge.md`
    - `book/docs/module1-ros2-nervous-system/urdf_humanoids.md`
    - `book/docs/module1-ros2-nervous-system/mini_control_pipeline.md`
- [ ] T007 [P] Verify `book/sidebars.js` and chapter file structure by running a local Docusaurus build

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel.

---

## Phase 3: User Story 1 - Learning Core ROS 2 Concepts (Priority: P1) 🎯 MVP

**Goal**: Students understand the fundamental architecture of ROS 2 (Nodes, Topics, Services, DDS).

**Independent Test**: Student can explain the role of each ROS 2 component and draw a simple diagram of a publisher-subscriber system (SC-002).

### Implementation for User Story 1

- [X] T008 [US1] Write content for "Introduction to ROS 2 as the Robotic Nervous System" in `book/docs/module1-ros2-nervous-system/intro_ros2.md`
- [X] T009 [US1] Write content for "ROS 2 Architecture Overview (DDS, Nodes, Executors)" in `book/docs/module1-ros2-nervous-system/ros2_architecture.md`
- [X] T010 [US1] Write conceptual content for "ROS 2 Nodes, Topics, and Services" in `book/docs/module1-ros2-nervous-system/nodes_topics_services.md`

---

## Phase 4: User Story 2 - Creating and Managing ROS 2 Communications (Priority: P1)

**Goal**: Students write Python code to create nodes that publish and subscribe to topics, and to create services.

**Independent Test**: Student can write a Python script that successfully runs a ROS 2 node, publishes a message, and is received by a subscriber (SC-001).

### Implementation for User Story 2

- [X] T011 [US2] Complete hands-on content for "ROS 2 Nodes, Topics, and Services" chapter in `book/docs/module1-ros2-nervous-system/nodes_topics_services.md`
- [X] T012 [P] [US2] Implement Python publisher example code (minimal, `rclpy`) in `book/docs/module1-ros2-nervous-system/code/simple_publisher.py`
- [X] T013 [P] [US2] Implement Python subscriber example code (minimal, `rclpy`) in `book/docs/module1-ros2-nervous-system/code/simple_subscriber.py`
- [X] T014 [P] [US2] Implement Python service example code (minimal, `rclpy`) in `book/docs/module1-ros2-nervous-system/code/simple_service.py`
- [ ] T015 [US2] Verify all code examples from `book/docs/module1-ros2-nervous-system/code/` run on ROS 2 Humble (SC-003)

---

## Phase 5: User Story 3 - Connecting AI to Robotics (Priority: P2)

**Goal**: Students learn how to use `rclpy` to connect a Python-based AI agent to a ROS 2 controller.

**Independent Test**: Student can write a Python script that takes a string input and translates it into a ROS 2 message (SC-001).

### Implementation for User Story 3

- [X] T016 [US3] Write content for "Bridging Python Agents to ROS 2 (rclpy)" chapter in `book/docs/module1-ros2-nervous-system/python_rclpy_bridge.md`
- [X] T017 [P] [US3] Implement Python `rclpy` bridge example code (e.g., text command to ROS 2 message) in `book/docs/module1-ros2-nervous-system/code/ai_bridge_node.py`
- [X] T018 [P] [US3] Implement simple control loop example code (receiving ROS 2 message to simulate action) in `book/docs/module1-ros2-nervous-system/code/simple_controller.py`
- [ ] T019 [US3] Verify all code examples from `book/docs/module1-ros2-nervous-system/code/` run on ROS 2 Humble (SC-003)

---

## Phase 6: User Story 4 - Defining a Humanoid Robot Structure (Priority: P2)

**Goal**: Students understand the structure of a URDF file for a simple humanoid robot.

**Independent Test**: Student can explain the purpose of `<link>`, `<joint>`, and `<sensor>` tags in a URDF file (SC-002).

### Implementation for User Story 4

- [X] T020 [US4] Write content for "Understanding URDF for Humanoid Robots" chapter in `book/docs/module1-ros2-nervous-system/urdf_humanoids.md`
- [X] T021 [P] [US4] Create simple humanoid URDF file (e.g., a 2-link arm) in `book/docs/module1-ros2-nervous-system/code/simple_humanoid.urdf`
- [X] T022 [US4] Include instructions/code for visualizing URDF in RViz in `book/docs/module1-ros2-nervous-system/urdf_humanoids.md`
- [ ] T023 [US4] Verify URDF loads correctly in RViz (SC-003)

---

## Phase 7: User Story 5 - Building a Mini-Control Pipeline (Priority: P3)

**Goal**: Students combine concepts of nodes, URDF, and Python controllers into a functional mini-control pipeline demo.

**Independent Test**: Student can run a single launch file that starts a simulation, a controller node, and the robot model, and see the robot perform a simple movement (SC-001).

### Implementation for User Story 5

- [X] T024 [US5] Write content for "Putting It All Together: A Mini-Control Pipeline" chapter in `book/docs/module1-ros2-nervous-system/mini_control_pipeline.md`
- [X] T025 [P] [US5] Integrate ROS 2 nodes, URDF, and Python controller into a single demo system in `book/docs/module1-ros2-nervous-system/code/mini_pipeline_nodes/`
- [X] T026 [US5] Create ROS 2 launch file for the mini-control pipeline demo in `book/docs/module1-ros2-nervous-system/code/mini_pipeline.launch.py`
- [ ] T027 [US5] Verify the complete mini-control pipeline demo runs successfully on ROS 2 Humble (SC-001, SC-003)

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final review, editing, and validation to ensure module quality and adherence to constraints.

- [ ] T028 Review and edit all chapter content for clarity, conciseness, and technical accuracy in `book/docs/module1-ros2-nervous-system/`
- [ ] T029 Verify all technical terminology across the module matches official ROS 2 standards (SC-004) in `book/docs/module1-ros2-nervous-system/`
- [ ] T030 Ensure module length is within 20-40 pages constraint (`book/docs/module1-ros2-nervous-system/`)
- [ ] T031 Run full Docusaurus build to verify no errors, warnings, or broken links for Module 1 (`book/`)
- [ ] T032 Verify all internal and external links within Module 1 content are functional (`book/docs/module1-ros2-nervous-system/`)
- [ ] T033 Ensure APA style citations (if any) are correctly formatted throughout Module 1 content (`book/docs/module1-ros2-nervous-system/`)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion.
  - User stories can then proceed in priority order (P1 -> P2 -> P3).
- **Polish (Phase 8)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2). No dependencies on other stories for its core content.
- **User Story 2 (P1)**: Can start after Foundational (Phase 2). Builds upon US1's conceptual understanding.
- **User Story 3 (P2)**: Can start after Foundational (Phase 2). Benefits from US2's practical ROS 2 communication.
- **User Story 4 (P2)**: Can start after Foundational (Phase 2). Independent of US1-US3 initially, but necessary for US5.
- **User Story 5 (P3)**: Can start after Foundational (Phase 2). Integrates concepts from US1, US2, US3, and US4.

### Within Each User Story

- Content writing tasks for a chapter should precede code implementation tasks if the code is embedded or closely explained in that chapter.
- Code implementation tasks (especially [P] tasks) can be parallelized.
- Verification tasks should be performed after relevant content and code are complete.

### Parallel Opportunities

- All tasks marked [P] can run in parallel (different files, no dependencies).
- Once the Foundational phase completes, different user stories can be worked on in parallel by different team members, especially those with P2 priority.
- Within User Story 2, T012, T013, T014 can be implemented in parallel.
- Within User Story 3, T017, T018 can be implemented in parallel.
- Within User Story 4, T021 can be created in parallel with other writing.
- Within User Story 5, T025 can be developed in parallel with chapter writing.

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3.  Complete Phase 3: User Story 1
4.  Complete Phase 4: User Story 2
5.  **STOP and VALIDATE**: Verify foundational ROS 2 concepts and communication examples. Test User Story 1 & 2 independently (SC-001, SC-002, SC-003).
6.  Deploy/demo if ready.

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready.
2.  Add User Story 1 → Test independently → Deploy/Demo.
3.  Add User Story 2 → Test independently → Deploy/Demo.
4.  Add User Story 3 → Test independently → Deploy/Demo.
5.  Add User Story 4 → Test independently → Deploy/Demo.
6.  Add User Story 5 → Test independently → Deploy/Demo.
7.  Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1.  Team completes Setup + Foundational together.
2.  Once Foundational is done:
    -   Developer A: User Story 1 & 2
    -   Developer B: User Story 3
    -   Developer C: User Story 4
    -   Developer D: User Story 5
3.  Stories complete and integrate independently.

---

## Notes

-   [P] tasks = different files, minimal dependencies.
-   [Story] label maps task to specific user story for traceability.
-   Each user story should be independently completable and testable.
-   Commit after each task or logical group.
-   Stop at any checkpoint to validate story independently.
-   Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence (unless explicitly managed).
