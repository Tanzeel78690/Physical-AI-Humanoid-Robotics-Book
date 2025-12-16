# Quickstart Guide: Module 1: The Robotic Nervous System (ROS 2)

## Prerequisites

Before starting this module, ensure you have:

1. **ROS 2 Humble Hawksbill** installed on your system
   - Follow the official installation guide: https://docs.ros.org/en/humble/Installation.html
   - Select the appropriate option for your OS (Ubuntu recommended for beginners)

2. **Python 3.8+** installed
   - Check with: `python3 --version`

3. **Basic Python programming knowledge**
   - Understanding of classes, functions, and modules
   - Familiarity with pip package management

4. **Text editor or IDE** for Python development

## Setting Up Your Development Environment

### 1. Create a ROS 2 Workspace

```bash
# Create workspace directory
mkdir -p ~/ros2_workspace/src
cd ~/ros2_workspace

# Source ROS 2 environment
source /opt/ros/humble/setup.bash
```

### 2. Install Required Python Packages

```bash
# Install rclpy and other ROS 2 Python packages
pip3 install rclpy

# For visualization
sudo apt update
sudo apt install ros-humble-rviz2
```

### 3. Verify Installation

```bash
# Check ROS 2 installation
ros2 --version

# Check Python ROS packages
python3 -c "import rclpy; print('rclpy imported successfully')"
```

## Your First ROS 2 Node

### 1. Create a Simple Publisher Node

Create a file named `simple_publisher.py`:

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimplePublisher(Node):

    def __init__(self):
        super().__init__('simple_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Hello World: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        self.i += 1


def main(args=None):
    rclpy.init(args=args)
    simple_publisher = SimplePublisher()

    try:
        rclpy.spin(simple_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        simple_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### 2. Create a Simple Subscriber Node

Create a file named `simple_subscriber.py`:

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimpleSubscriber(Node):

    def __init__(self):
        super().__init__('simple_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'I heard: "{msg.data}"')


def main(args=None):
    rclpy.init(args=args)
    simple_subscriber = SimpleSubscriber()

    try:
        rclpy.spin(simple_subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        simple_subscriber.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### 3. Run the Publisher and Subscriber

Open two terminal windows:

**Terminal 1** (Publisher):
```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_workspace
python3 simple_publisher.py
```

**Terminal 2** (Subscriber):
```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_workspace
python3 simple_subscriber.py
```

You should see the publisher sending messages and the subscriber receiving them.

## Basic Service Example

### 1. Create a Simple Service Server

Create `simple_service_server.py`:

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class SimpleServiceServer(Node):

    def __init__(self):
        super().__init__('simple_service_server')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Returning {request.a} + {request.b} = {response.sum}')
        return response


def main(args=None):
    rclpy.init(args=args)
    simple_service_server = SimpleServiceServer()

    try:
        rclpy.spin(simple_service_server)
    except KeyboardInterrupt:
        pass
    finally:
        simple_service_server.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

### 2. Create a Simple Service Client

Create `simple_service_client.py`:

```python
#!/usr/bin/env python3

import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class SimpleServiceClient(Node):

    def __init__(self):
        super().__init__('simple_service_client')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()


def main():
    rclpy.init()

    simple_service_client = SimpleServiceClient()
    response = simple_service_client.send_request(int(sys.argv[1]), int(sys.argv[2]))

    if response is not None:
        print(f'Result of add_two_ints: {response.sum}')
    else:
        print('Service call failed')

    simple_service_client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## Working with URDF

### 1. Create a Simple Humanoid URDF

Create `simple_humanoid.urdf`:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- Base Link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.2 0.1 0.1"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
  </link>

  <!-- Torso -->
  <link name="torso">
    <visual>
      <geometry>
        <box size="0.3 0.2 0.4"/>
      </geometry>
      <material name="red">
        <color rgba="1 0 0 1"/>
      </material>
    </visual>
  </link>

  <joint name="base_to_torso" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 0.3"/>
  </joint>

  <!-- Head -->
  <link name="head">
    <visual>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
  </link>

  <joint name="torso_to_head" type="fixed">
    <parent link="torso"/>
    <child link="head"/>
    <origin xyz="0 0 0.3"/>
  </joint>

  <!-- Left Arm -->
  <link name="left_upper_arm">
    <visual>
      <geometry>
        <cylinder length="0.3" radius="0.05"/>
      </geometry>
      <material name="green">
        <color rgba="0 1 0 1"/>
      </material>
    </visual>
  </link>

  <joint name="left_shoulder" type="revolute">
    <parent link="torso"/>
    <child link="left_upper_arm"/>
    <origin xyz="0.2 0 0.1"/>
    <axis xyz="0 1 0"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>
</robot>
```

### 2. Visualize the URDF in RViz

```bash
# Launch RViz with the URDF
ros2 run rviz2 rviz2 -d /opt/ros/humble/share/rviz2/default.rviz

# In another terminal, publish the robot state
ros2 run robot_state_publisher robot_state_publisher --robot-description-file simple_humanoid.urdf
```

## Python Agent Bridge Example

Create `python_agent_bridge.py` that demonstrates connecting an AI agent to ROS 2:

```python
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist


class PythonAgentBridge(Node):
    """
    Demonstrates how a Python AI agent can connect to ROS 2
    to control a robot's movement.
    """

    def __init__(self):
        super().__init__('python_agent_bridge')

        # Publisher for robot commands
        self.cmd_vel_publisher = self.create_publisher(Twist, '/cmd_vel', 10)

        # Subscriber for sensor data
        self.sensor_subscriber = self.create_subscription(
            String,
            '/sensor_data',
            self.sensor_callback,
            10
        )

        # Timer for AI decision-making loop
        self.timer = self.create_timer(0.1, self.agent_decision_loop)

        self.get_logger().info('Python Agent Bridge initialized')

    def sensor_callback(self, msg):
        """Process incoming sensor data from the robot"""
        self.get_logger().info(f'Received sensor data: {msg.data}')
        # Here an AI agent would process the sensor data

    def agent_decision_loop(self):
        """Simulate AI decision-making process"""
        # In a real implementation, this would contain AI logic
        # For now, we'll send a simple movement command

        cmd = Twist()
        cmd.linear.x = 0.5  # Move forward at 0.5 m/s
        cmd.angular.z = 0.2  # Turn right at 0.2 rad/s

        self.cmd_vel_publisher.publish(cmd)
        self.get_logger().info('Sent movement command from AI agent')


def main(args=None):
    rclpy.init(args=args)
    agent_bridge = PythonAgentBridge()

    try:
        rclpy.spin(agent_bridge)
    except KeyboardInterrupt:
        pass
    finally:
        agent_bridge.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

## Testing Your Setup

To verify everything is working correctly:

1. **Check ROS 2 environment**:
   ```bash
   echo $ROS_DISTRO  # Should output "humble"
   ```

2. **List available nodes**:
   ```bash
   ros2 node list
   ```

3. **List available topics**:
   ```bash
   ros2 topic list
   ```

4. **Run a simple test**:
   ```bash
   ros2 topic pub /test std_msgs/String "data: 'Hello ROS 2'"
   ```

## Next Steps

After completing this quickstart:

1. Proceed to Chapter 1: Introduction to ROS 2 as the Robotic Nervous System
2. Practice creating more complex nodes and communication patterns
3. Experiment with different message types
4. Start building your first humanoid robot URDF model
5. Explore how to integrate AI decision-making with ROS 2 systems

Remember: All code examples in this module are designed to run on ROS 2 Humble and follow the official ROS 2 documentation terminology and best practices.