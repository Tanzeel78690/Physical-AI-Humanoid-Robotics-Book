# ROS 2 Nodes, Topics, and Services

In the previous chapter, we introduced Nodes as the building blocks of a ROS 2 application and DDS as the communication backbone. Now, let's dive into the primary mechanisms nodes use to communicate: **Topics** and **Services**.

## Topics: Asynchronous Data Streaming

**Topics** are the fundamental way for nodes to exchange asynchronous, many-to-many streaming data. Think of topics as named data buses or message queues. Nodes interested in a particular type of data can "subscribe" to a topic, while nodes producing that data can "publish" messages to it.

**Key Characteristics of Topics:**
-   **Publish/Subscribe Pattern**:
    -   **Publisher**: A node that sends messages to a topic.
    -   **Subscriber**: A node that receives messages from a topic.
-   **Asynchronous**: Publishers send messages without waiting for subscribers to acknowledge receipt. Subscribers receive messages as they are published.
-   **Many-to-Many**: Multiple publishers can send messages to the same topic, and multiple subscribers can receive messages from the same topic.
-   **Message Types**: Each topic has an associated **message type**, which defines the structure of the data being exchanged. For example, `sensor_msgs/msg/LaserScan` for laser range data or `std_msgs/msg/String` for simple text.
-   **Decentralized**: Publishers and subscribers connect directly through DDS, without a central message broker.

**When to use Topics:**
-   Continuous data streams (e.g., sensor readings like IMU, camera images, lidar scans).
-   Status updates (e.g., robot pose, joint states).
-   Any communication where the publisher doesn't need a direct response from the subscriber.

## Services: Synchronous Request/Response

**Services** are used for synchronous, one-to-one communication where a node needs to send a request and immediately wait for a response. Unlike topics, services involve a clear client-server interaction.

**Key Characteristics of Services:**
-   **Client/Server Pattern**:
    -   **Server**: A node that provides a service, listening for requests.
    -   **Client**: A node that sends a request to a service server and waits for a response.
-   **Synchronous**: The client blocks (waits) until it receives a response from the server or a timeout occurs.
-   **One-to-One**: A single client typically sends a request to a single server instance.
-   **Service Types**: Similar to message types, each service has a **service type** that defines the structure of both the request and the response messages.
-   **Guaranteed Delivery**: Services typically guarantee that a request will either receive a response or indicate a failure.

**When to use Services:**
-   Discrete, single-shot operations (e.g., "get current robot pose", "set a joint to a specific angle", "trigger an action").
-   Tasks that require immediate feedback or a result before proceeding.
-   Configuration changes (e.g., "change sensor frequency").

## Actions: Long-Running Goal-Oriented Tasks

While Topics and Services cover a wide range of communication needs, some tasks are long-running and require constant feedback on their progress, as well as the ability to be preempted. For these scenarios, ROS 2 provides **Actions**.

**Actions** are built on top of topics and services, providing a more complex communication pattern for goal-oriented tasks that might take a significant amount of time to complete. They extend the service concept by allowing:
-   **Feedback**: The client receives continuous updates on the action's progress.
-   **Preemption**: The client can cancel the action if needed.
-   **Result**: The client receives a final result when the action is completed.

**Key Components of Actions:**
-   **Action Client**: Sends a goal request, receives feedback, and eventually gets a result.
-   **Action Server**: Receives goal requests, executes the task, sends feedback, and provides a final result.

**When to use Actions:**
-   Navigation tasks (e.g., "go to a specific waypoint").
-   Manipulation tasks (e.g., "pick up an object").
-   Any long-duration task where progress monitoring and possible cancellation are important.

## Communication Summary

| Mechanism | Communication Type | Pattern             | Use Case                                  |
|-----------|--------------------|---------------------|-------------------------------------------|
| Topic     | Asynchronous       | Publish/Subscribe   | Continuous data streams, status updates   |
| Service   | Synchronous        | Request/Response    | Single-shot operations, configuration     |
| Action    | Asynchronous       | Goal/Feedback/Result| Long-running tasks with progress monitoring|

Understanding these communication primitives is fundamental to designing and implementing robust ROS 2 applications. In the next section, we'll get hands-on with Python examples for Topics and Services.
## Hands-on Examples in Python (rclpy)

Let's put the concepts of Topics and Services into practice with Python examples using `rclpy`, the ROS 2 client library for Python.

### 1. Publisher-Subscriber Example: "Talker-Listener"

This classic ROS 2 example demonstrates a node (the "talker") publishing messages to a topic, and another node (the "listener") subscribing to that topic to receive the messages.

#### Create the ROS 2 Package

First, ensure you have a ROS 2 workspace set up (refer to `quickstart.md`). We'll create a simple Python package within your workspace `src` directory:

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_python_pkg
cd my_python_pkg
python -m venv venv
source venv/bin/activate
pip install -e .
```

#### Publisher Node (`talker.py`)

Create a file named `talker.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello ROS 2: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### Subscriber Node (`listener.py`)

Create a file named `listener.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### Update `setup.py`

In `~/ros2_ws/src/my_python_pkg/setup.py`, add the entry points for your executables:

```python
from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_python_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][y|m]'))), # Add this line
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='you@example.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = my_python_pkg.talker:main',
            'listener = my_python_pkg.listener:main',
        ],
    },
)
```

#### Build and Run

From your `~/ros2_ws` directory, build the package:

```bash
colcon build --packages-select my_python_pkg
source install/setup.bash
```

Now, open two terminals. In the first, run the talker:

```bash
ros2 run my_python_pkg talker
```

In the second, run the listener:

```bash
ros2 run my_python_pkg listener
```

You should see the talker publishing "Hello ROS 2: X" and the listener receiving "I heard: Hello ROS 2: X".

### 2. Service Example: "Add Two Integers"

This example demonstrates a node acting as a service server that adds two integers, and a client node requesting this service.

#### Define the Service Interface

First, create a `srv` directory in `~/ros2_ws/src/my_python_pkg/srv` and add a file `AddTwoInts.srv`:

```
int64 a
int64 b
---
int64 sum
```

#### Update `package.xml`

Add these lines to `~/ros2_ws/src/my_python_pkg/package.xml` for `build_depends` and `exec_depends`:

```xml
  <build_depend>rosidl_default_generators</build_depend>
  <exec_depend>rosidl_default_runtime</exec_depend>
  <member_of_group>rosidl_interface_packages</member_of_group>
```

#### Update `setup.py`

Modify `setup.py` to include the new service definition. Add `MessageGeneration` as a dependency and specify the `AddTwoInts` service:

```python
from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'my_python_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][y|m]'))),
        (os.path.join('share', package_name, 'srv'), glob('srv/*.srv')), # Add this line
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='you@example.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = my_python_pkg.talker:main',
            'listener = my_python_pkg.listener:main',
            'add_two_ints_server = my_python_pkg.add_two_ints_server:main',
            'add_two_ints_client = my_python_pkg.add_two_ints_client:main',
        ],
    },
)
```

#### Service Server Node (`add_two_ints_server.py`)

Create `add_two_ints_server.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
import rclpy
from rclpy.node import Node
from my_python_pkg.srv import AddTwoInts # Import your service definition

class AddTwoIntsService(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)
        self.get_logger().info('AddTwoInts Service is ready.')

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info('Incoming request\na: %d b: %d' % (request.a, request.b))
        self.get_logger().info('Sending response: %d' % response.sum)
        return response

def main(args=None):
    rclpy.init(args=args)
    add_two_ints_service = AddTwoIntsService()
    rclpy.spin(add_two_ints_service)
    add_two_ints_service.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### Service Client Node (`add_two_ints_client.py`)

Create `add_two_ints_client.py` in `~/ros2_ws/src/my_python_pkg/my_python_pkg/`:

```python
import sys
import rclpy
from rclpy.node import Node
from my_python_pkg.srv import AddTwoInts # Import your service definition

class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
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

def main(args=None):
    rclpy.init(args=args)
    add_two_ints_client = AddTwoIntsClient()
    response = add_two_ints_client.send_request(int(sys.argv[1]), int(sys.argv[2]))
    add_two_ints_client.get_logger().info(
        'Result of add_two_ints: for %d + %d = %d' %
        (int(sys.argv[1]), int(sys.argv[2]), response.sum))
    add_two_ints_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

#### Build and Run

From your `~/ros2_ws` directory, rebuild the package after adding service definitions and updating `setup.py`:

```bash
colcon build --packages-select my_python_pkg
source install/setup.bash
```

Now, open two terminals. In the first, run the service server:

```bash
ros2 run my_python_pkg add_two_ints_server
```

In the second, run the service client with two numbers:

```bash
ros2 run my_python_pkg add_two_ints_client 5 3
```

You should see the server processing the request and the client receiving the sum (8).