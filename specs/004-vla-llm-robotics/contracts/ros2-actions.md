# ROS 2 Actions: The AI-Robot Brain: Vision-Language-Action (VLA)

This document outlines the expected ROS 2 Action interfaces that the Python agent will use to execute LLM-generated plans. Since the specific primitive actions for robot control (e.g., navigation, manipulation) are contextual, this document defines a generic structure and provides examples of such actions.

## Generic ROS 2 Action Structure

Each ROS 2 Action interface is defined by three message types: Goal, Result, and Feedback.

### `ActionName.action` definition

```
# Goal
[Goal_Type] goal_field_1
[Goal_Type] goal_field_2
---
# Result
[Result_Type] result_field_1
---
# Feedback
[Feedback_Type] feedback_field_1
```

## Example ROS 2 Actions

Here are conceptual examples of the types of ROS 2 Actions that the LLM might generate and the Python agent will execute.

### 1. `NavigateToPose.action`

**Description**: Commands the robot to navigate to a specified 2D pose in the map frame.

```
# Goal
geometry_msgs/PoseStamped pose
---
# Result
bool success
string message
---
# Feedback
geometry_msgs/PoseStamped current_pose
float32 distance_remaining
```

**Usage**:
- **Goal**: Send a target `PoseStamped` message.
- **Result**: `success` indicates if the navigation reached the goal. `message` provides status.
- **Feedback**: Provides continuous updates on the robot's `current_pose` and `distance_remaining` to the goal.

### 2. `PickObject.action`

**Description**: Commands the robot to pick up a specified object. This would involve perception and manipulation primitives.

```
# Goal
string object_id          # Identifier for the object to pick (e.g., "red_cube")
geometry_msgs/Point target_location # Optional: specific location if object_id is ambiguous
---
# Result
bool success
string message
---
# Feedback
string status_message     # Current status (e.g., "approaching_object", "grasping", "lifting")
float32 progress_percentage
```

**Usage**:
- **Goal**: Specify `object_id` and optionally `target_location`.
- **Result**: `success` indicates if the object was successfully picked.
- **Feedback**: Provides real-time `status_message` and `progress_percentage`.

### 3. `PlaceObject.action`

**Description**: Commands the robot to place a currently held object at a specified location.

```
# Goal
string object_id          # Identifier for the object to place
geometry_msgs/PoseStamped target_pose # Target pose for placing the object
---
# Result
bool success
string message
---
# Feedback
string status_message     # Current status (e.g., "moving_to_target", "releasing")
float32 progress_percentage
```

### 4. `DetectObject.action`

**Description**: Commands the robot to detect a specific type of object in its current field of view or by scanning.

```
# Goal
string object_type        # Type of object to detect (e.g., "red_cube", "bottle")
---
# Result
bool success
string message
sensor_msgs/PointCloud2 object_cloud # Point cloud data of detected object
geometry_msgs/PoseStamped object_pose # Pose of detected object
---
# Feedback
string status_message     # Current status (e.g., "scanning", "processing_image")
```

## ROS 2 Topics/Services for Status and State

While actions handle task execution, certain system states and commands might be better handled by topics or services.

### Topics

- **`/robot_state`**: `sensor_msgs/JointState` or `geometry_msgs/PoseStamped` for current robot pose/joint configuration.
- **`/perception/objects`**: `visualization_msgs/MarkerArray` or custom message for detected objects in the environment.

### Services

- **`/reset_robot`**: `std_srvs/srv/Empty` to reset robot to a known state.
- **`/get_manipulator_state`**: Custom service to query the current state of the robot's manipulator.

These interfaces form the contractual basis for the VLA pipeline, allowing the LLM to generate plans using these defined primitives, and the Python agent to execute them reliably.
