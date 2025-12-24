# Building a Mini Digital Twin

This chapter brings together all the concepts and components we've explored so far to construct a complete "mini digital twin." You will learn how to implement basic control over your humanoid robot in Gazebo via ROS 2 and observe its synchronized behavior in the Unity visualization. This demonstrates the closed-loop interaction between the physical and virtual models.

## Control Concepts

In robotics, control systems are designed to manipulate a robot's behavior to achieve desired outcomes. For our digital twin, we'll focus on position control, where we command the robot's joints to move to specific angles.

-   **Command Interface**: ROS 2 provides standardized interfaces for sending commands to robots (e.g., joint commands, velocity commands).
-   **Controllers**: Software modules that take commands and translate them into motor signals, while also reporting the robot's state. `ros2_control` is a powerful framework in ROS 2 for this purpose.

## ROS 2 Control with `ros2_control`

The `ros2_control` framework allows a flexible and standardized way to manage robot hardware and control loops.

1.  **URDF Integration**: We extended our `humanoid_basic.urdf` to include a `<ros2_control>` tag, which describes the hardware interfaces available on our robot (e.g., position command interface for `base_to_right_arm` joint).

    ```xml
    <!-- Excerpt from humanoid_basic.urdf -->
    <ros2_control name="HumanoidHardware" type="system">
        <hardware>
            <plugin>gazebo_ros2_control/GazeboSystem</plugin>
        </hardware>
        <joint name="base_to_right_arm">
            <command_interface name="position">
                <param name="min">-1.57</param>
                <param name="max">1.57</param>
            </command_interface>
            <state_interface name="position"/>
            <state_interface name="velocity"/>
        </joint>
    </ros2_control>

    <gazebo>
        <plugin filename="libgazebo_ros2_control.so" name="gazebo_ros2_control">
            <parameters>$(find humanoid_robot_gazebo)/config/humanoid_controllers.yaml</parameters>
        </plugin>
    </gazebo>
    ```

    This configuration tells Gazebo to use the `gazebo_ros2_control` plugin to expose the robot's joints to `ros2_control`.

2.  **Controller Configuration (YAML)**: We define which controllers to use and their parameters in a YAML file (`humanoid_controllers.yaml`).

    ```yaml
    # book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/config/humanoid_controllers.yaml
    controller_manager:
      ros__parameters:
        update_rate: 100 # Hz

        joint_state_broadcaster:
          type: joint_state_broadcaster/JointStateBroadcaster

        joint_group_position_controller:
          type: position_controllers/JointGroupPositionController

    joint_group_position_controller:
      ros__parameters:
        joints:
          - base_to_right_arm
        interface_name: position
        command_interface: position
        state_interface:
          - position
          - velocity
    ```
    This configures a `JointStateBroadcaster` (to publish joint states) and a `JointGroupPositionController` to control our single `base_to_right_arm` joint.

3.  **Launch File Updates**: The `basic_humanoid.launch.py` was updated to:
    -   Load the `ros2_control_node` (controller manager).
    -   Load and activate the `joint_state_broadcaster` and `joint_group_position_controller`.

    ```python
    # Excerpt from book/docs/module2-digital-twin/code/ros2_workspace/src/humanoid_robot_gazebo/launch/basic_humanoid.launch.py
    # ros2_control Controller Manager
    Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[{'robot_description': robot_description,
                     'use_sim_time': LaunchConfiguration('use_sim_time')},
                    controllers_yaml_path], # Load controllers config
        output={
            'stdout': 'screen',
            'stderr': 'screen',
        },
        emulate_tty=True,
        name='controller_manager'
    ),

    # Load controllers
    ExecuteProcess(
        cmd=['ros2', 'control', 'load_controller', '--set-state', 'active', 'joint_state_broadcaster'],
        output='screen'
    ),
    ExecuteProcess(
        cmd=['ros2', 'control', 'load_controller', '--set-state', 'active', 'joint_group_position_controller'],
        output='screen'
    ),
    ```

## Implementing a Simple ROS 2 Controller Node

We've created a Python node (`simple_controller.py`) that periodically publishes position commands to the `joint_group_position_controller`. This node will make the robot's arm move back and forth.

```python
# book/docs/module2-digital-twin/code/ros2_nodes/simple_controller.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import time

class SimpleController(Node):
    def __init__(self):
        super().__init__('simple_controller')
        self.publisher_ = self.create_publisher(Float64MultiArray, '/joint_group_position_controller/commands', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('SimpleController node started, publishing to /joint_group_position_controller/commands')
        self.joint_position = 0.0
        self.direction = 1

    def timer_callback(self):
        msg = Float64MultiArray()
        self.joint_position += self.direction * 0.1
        if self.joint_position > 1.0 or self.joint_position < -1.0:
            self.direction *= -1
        
        msg.data = [self.joint_position]
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing joint command: {self.joint_position:.2f}')

def main(args=None):
    rclpy.init(args=args)
    simple_controller = SimpleController()
    rclpy.spin(simple_controller)
    simple_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

To run the controller:
```bash
source install/setup.bash
ros2 run humanoid_robot_gazebo simple_controller.py
```

## Integrating All Components: The Mini Digital Twin

With the Gazebo simulation, Unity visualization, sensor data, and now control, we can demonstrate a complete mini digital twin:

1.  **Launch Gazebo with Robot and Controllers**:
    ```bash
    source install/setup.bash
    ros2 launch humanoid_robot_gazebo basic_humanoid.launch.py
    ```
2.  **Start ROS 2 Simple Controller**:
    ```bash
    source install/setup.bash
    ros2 run humanoid_robot_gazebo simple_controller.py
    ```
3.  **Launch Unity Visualization**: Open your Unity `HumanoidViewer` project, ensure ROS connection settings are correct, and enter Play Mode.

You should now observe:
- The humanoid robot in Gazebo moving its arm according to the `simple_controller.py` commands.
- The Unity visualization mirroring this movement in real-time.
- Sensor data (LiDAR, Depth, IMU) being published from Gazebo (which you can inspect with `ros2 topic echo` and the `sensor_data_viewer.py` node).

This integrated setup exemplifies how a digital twin allows for comprehensive simulation, visualization, and interaction with a virtual representation of a physical system.
