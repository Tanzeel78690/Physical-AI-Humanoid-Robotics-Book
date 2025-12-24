# Simulating Sensors (LiDAR, Depth, IMU)

Sensors are the eyes and ears of a robot, allowing it to perceive its environment. In this chapter, we will integrate virtual sensors into our humanoid robot model within Gazebo, configure Gazebo plugins to publish sensor data via ROS 2 topics, and explore basic methods for visualizing this data.

## Sensor Integration in URDF

To add a virtual sensor to your robot, you define a new link and a fixed joint to attach it to an existing link (e.g., `base_link`). Then, you use Gazebo-specific URDF extensions (`<gazebo>`) to define the sensor's properties and its associated ROS 2 plugin.

### Example: Adding a LiDAR Sensor

Below is an example of adding a LiDAR sensor to the `humanoid_basic.urdf` model. It defines a `lidar_link`, a fixed joint `base_to_lidar`, and a Gazebo `gpu_ray` sensor plugin that publishes `sensor_msgs/PointCloud2` data to the `/lidar/points` topic.

```xml
<link name="lidar_link">
  <visual>
    <geometry>
      <cylinder radius="0.02" length="0.05"/>
    </geometry>
    <material name="black">
      <color rgba="0 0 0 1"/>
    </material>
  </visual>
  <collision>
    <geometry>
      <cylinder radius="0.02" length="0.05"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="0.1"/>
    <inertia ixx="0.0001" ixy="0.0" ixz="0.0" iyy="0.0001" iyz="0.0" izz="0.0001"/>
  </inertial>
</link>

<joint name="base_to_lidar" type="fixed">
  <parent link="base_link"/>
  <child link="lidar_link"/>
  <origin xyz="0 0 0.25" rpy="0 0 0"/>
</joint>

<gazebo reference="lidar_link">
  <sensor type="gpu_ray" name="gpu_lidar">
    <pose>0 0 0 0 0 0</pose>
    <visualize>true</visualize>
    <update_rate>10</update_rate>
    <ray>
      <scan>
        <horizontal>
          <samples>640</samples>
          <resolution>1</resolution>
          <min_angle>-1.5708</min_angle>
          <max_angle>1.5708</max_angle>
        </horizontal>
        <vertical>
          <samples>1</samples>
          <resolution>1</resolution>
          <min_angle>0</min_angle>
          <max_angle>0</max_angle>
        </vertical>
      </scan>
      <range>
        <min>0.1</min>
        <max>10.0</max>
        <resolution>0.01</resolution>
      </range>
    </ray>
    <plugin name="gazebo_ros_lidar_controller" filename="libgazebo_ros_ray_sensor.so">
      <ros>
        <argument>~/out:=/lidar/points</argument>
        <namespace>/lidar</namespace>
      </ros>
      <output_type>sensor_msgs/PointCloud2</output_type>
      <frame_name>lidar_link</frame_name>
    </plugin>
  </sensor>
</gazebo>
```

### Example: Adding a Depth Camera

Similarly, a depth camera can be integrated. This involves a `depth_camera_link`, a fixed joint, and a `depth_camera` sensor plugin using `libgazebo_ros_depth_camera.so` to publish `sensor_msgs/Image` and `sensor_msgs/CameraInfo` data to `/depth_camera/image_raw` and `/depth_camera/camera_info` respectively.

```xml
<link name="depth_camera_link">
  <visual>
    <geometry>
      <box size="0.03 0.1 0.03"/>
    </geometry>
    <material name="green">
      <color rgba="0 0.8 0 1"/>
    </material>
  </visual>
  <collision>
    <geometry>
      <box size="0.03 0.1 0.03"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="0.05"/>
    <inertia ixx="0.00001" ixy="0.0" ixz="0.0" iyy="0.00001" iyz="0.0" izz="0.00001"/>
  </inertial>
</link>

<joint name="base_to_depth_camera" type="fixed">
  <parent link="base_link"/>
  <child link="depth_camera_link"/>
  <origin xyz="0.1 0 0.2" rpy="0 1.5708 0"/>
</joint>

<gazebo reference="depth_camera_link">
  <sensor type="depth_camera" name="depth_camera">
    <pose>0 0 0 0 0 0</pose>
    <visualize>true</visualize>
    <update_rate>10</update_rate>
    <camera name="head">
      <horizontal_fov>1.047</horizontal_fov>
      <image>
        <width>640</width>
        <height>480</height>
        <format>R8G8B8</format>
      </image>
      <clip>
        <near>0.1</near>
        <far>10</far>
      </clip>
    </camera>
    <plugin name="camera_controller" filename="libgazebo_ros_depth_camera.so">
      <ros>
        <argument>~/image_raw:=/depth_camera/image_raw</argument>
        <argument>~/camera_info:=/depth_camera/camera_info</argument>
        <namespace>/depth_camera</namespace>
      </ros>
      <camera_name>depth_camera</camera_name>
      <frame_name>depth_camera_link</frame_name>
      <hack_baseline>0.07</hack_baseline>
    </plugin>
  </sensor>
</gazebo>
```

### Example: Adding an IMU Sensor

An IMU sensor can also be added using a dedicated link, fixed joint, and a `imu` sensor plugin with `libgazebo_ros_imu_sensor.so`. It publishes `sensor_msgs/Imu` data to the `/imu/data` topic.

```xml
<link name="imu_link">
  <visual>
    <geometry>
      <box size="0.02 0.02 0.01"/>
    </geometry>
    <material name="yellow">
      <color rgba="0.8 0.8 0 1"/>
    </material>
  </visual>
  <collision>
    <geometry>
      <box size="0.02 0.02 0.01"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="0.01"/>
    <inertia ixx="0.000001" ixy="0.0" ixz="0.0" iyy="0.000001" izz="0.000001"/>
  </inertial>
</link>

<joint name="base_to_imu" type="fixed">
  <parent link="base_link"/>
  <child link="imu_link"/>
  <origin xyz="-0.05 0 0.2" rpy="0 0 0"/>
</joint>

<gazebo reference="imu_link">
  <sensor type="imu" name="imu_sensor">
    <always_on>true</always_on>
    <update_rate>100</update_rate>
    <visualize>true</visualize>
    <imu>
      <angular_velocity>
        <x>0.0002</x>
        <y>0.0002</y>
        <z>0.0002</z>
      </angular_velocity>
      <linear_acceleration>
        <x>0.0017</x>
        <y>0.0017</y>
        <z>0.0017</z>
      </linear_acceleration>
    </imu>
    <plugin name="imu_plugin" filename="libgazebo_ros_imu_sensor.so">
      <ros>
        <argument>~/out:=/imu/data</argument>
        <namespace>/imu</namespace>
      </ros>
      <frame_name>imu_link</frame_name>
      <topic_name>data</topic_name>
      <gaussianNoise>0.0</gaussianNoise>
      <updateRate>100</updateRate>
    </plugin>
  </sensor>
</gazebo>
```

## Visualizing Sensor Data

### Using ROS 2 Nodes (Python)

A simple Python ROS 2 node can be used to subscribe to sensor topics, echo their data to the console, and even perform basic plotting for immediate feedback.

```python
# book/docs/module2-digital-twin/code/ros2_nodes/sensor_data_viewer.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, Image, Imu
import numpy as np
import matplotlib.pyplot as plt

class SensorDataViewer(Node):
    def __init__(self):
        super().__init__('sensor_data_viewer')

        self.lidar_subscription = self.create_subscription(
            PointCloud2, '/lidar/points', self.lidar_callback, 10)
        self.get_logger().info('Subscribing to /lidar/points topic')

        self.depth_image_subscription = self.create_subscription(
            Image, '/depth_camera/image_raw', self.depth_image_callback, 10)
        self.get_logger().info('Subscribing to /depth_camera/image_raw topic')

        self.imu_subscription = self.create_subscription(
            Imu, '/imu/data', self.imu_callback, 10)
        self.get_logger().info('Subscribing to /imu/data topic')

        # Matplotlib figures for basic visualization
        self.fig_lidar, self.ax_lidar = plt.subplots()
        self.fig_depth, self.ax_depth = plt.subplots()
        self.fig_imu, self.ax_imu = plt.subplots() # IMU plot placeholder
        self.fig_lidar.show()
        self.fig_depth.show()
        self.fig_imu.show()

    def lidar_callback(self, msg: PointCloud2):
        self.get_logger().info(f'Received LiDAR data: {msg.width * msg.height} points')
        try:
            points = np.frombuffer(msg.data, dtype=np.float32)
            num_fields = len(msg.fields)
            if num_fields >= 3:
                points = points.reshape(-1, num_fields)
                if points.shape[0] > 0:
                    x = points[:, 0]
                    y = points[:, 1]
                    self.ax_lidar.clear()
                    self.ax_lidar.scatter(x, y, s=1)
                    self.ax_lidar.set_title('LiDAR Point Cloud (XY-view)')
                    self.fig_lidar.canvas.draw_idle()
        except Exception as e:
            self.get_logger().error(f"Error processing LiDAR data: {e}")

    def depth_image_callback(self, msg: Image):
        self.get_logger().info(f'Received Depth Image: {msg.width}x{msg.height}')
        try:
            depth_image = np.frombuffer(msg.data, dtype=np.float32).reshape(msg.height, msg.width)
            self.ax_depth.clear()
            self.ax_depth.imshow(depth_image, cmap='gray')
            self.ax_depth.set_title('Depth Camera Image')
            self.fig_depth.canvas.draw_idle()
        except Exception as e:
            self.get_logger().error(f"Error processing Depth Image: {e}")

    def imu_callback(self, msg: Imu):
        self.get_logger().info(f'Received IMU data - Lin Accel: {msg.linear_acceleration.x:.2f}, {msg.linear_acceleration.y:.2f}, {msg.linear_acceleration.z:.2f}')
        # For real-time IMU plotting, a more sophisticated approach storing history would be needed.
        pass

def main(args=None):
    rclpy.init(args=args)
    sensor_data_viewer = SensorDataViewer()
    rclpy.spin(sensor_data_viewer)
    sensor_data_viewer.destroy_node()
    rclpy.shutdown()
    plt.close('all')

if __name__ == '__main__':
    main()
```

To run this node:
```bash
source install/setup.bash
ros2 run humanoid_robot_gazebo sensor_data_viewer.py
```

### Visualizing in Unity

Integrating sensor data visualization into Unity provides a more immersive and high-fidelity experience. This typically involves:

1.  **Creating ROS 2 Subscribers in Unity**: Similar to the joint state subscriber, create C# scripts that subscribe to `/lidar/points`, `/depth_camera/image_raw`, and `/imu/data` topics.
2.  **Processing Data**: Convert ROS 2 message data into Unity-compatible formats. For point clouds, this means generating meshes or particle systems. For depth images, converting to textures.
3.  **Rendering**: Display the processed data within the Unity scene. For point clouds, this could be millions of points, so optimization techniques are crucial.

This manual task (T028) would detail the specific implementation within the Unity project.
