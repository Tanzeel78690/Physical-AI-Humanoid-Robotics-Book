import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, Image, Imu
import numpy as np
import matplotlib.pyplot as plt

class SensorDataViewer(Node):
    def __init__(self):
        super().__init__('sensor_data_viewer')

        # LiDAR Subscriber
        self.lidar_subscription = self.create_subscription(
            PointCloud2,
            '/lidar/points',
            self.lidar_callback,
            10
        )
        self.lidar_subscription # prevent unused variable warning
        self.get_logger().info('Subscribing to /lidar/points topic')

        # Depth Camera Image Subscriber
        self.depth_image_subscription = self.create_subscription(
            Image,
            '/depth_camera/image_raw',
            self.depth_image_callback,
            10
        )
        self.depth_image_subscription # prevent unused variable warning
        self.get_logger().info('Subscribing to /depth_camera/image_raw topic')

        # IMU Subscriber
        self.imu_subscription = self.create_subscription(
            Imu,
            '/imu/data',
            self.imu_callback,
            10
        )
        self.imu_subscription # prevent unused variable warning
        self.get_logger().info('Subscribing to /imu/data topic')

        self.fig_lidar, self.ax_lidar = plt.subplots()
        self.fig_depth, self.ax_depth = plt.subplots()
        self.fig_imu, self.ax_imu = plt.subplots()
        self.fig_lidar.show()
        self.fig_depth.show()
        self.fig_imu.show()

    def lidar_callback(self, msg: PointCloud2):
        self.get_logger().info(f'Received LiDAR data: {msg.width * msg.height} points')
        # Simple plot for LiDAR points (e.g., first few points for demonstration)
        # Note: This is a very basic visualization and might not work well for large point clouds
        # For proper visualization, RViz or a dedicated point cloud viewer is recommended.
        try:
            points = np.frombuffer(msg.data, dtype=np.float32)
            # Assuming XYZRGB or XYZ fields, take first 3 for X, Y, Z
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
        # Convert ROS Image message to numpy array and display
        try:
            # Assuming 32-bit float depth image
            depth_image = np.frombuffer(msg.data, dtype=np.float32).reshape(msg.height, msg.width)
            self.ax_depth.clear()
            self.ax_depth.imshow(depth_image, cmap='gray')
            self.ax_depth.set_title('Depth Camera Image')
            self.fig_depth.canvas.draw_idle()
        except Exception as e:
            self.get_logger().error(f"Error processing Depth Image: {e}")

    def imu_callback(self, msg: Imu):
        self.get_logger().info(f'Received IMU data - Lin Accel: {msg.linear_acceleration.x:.2f}, {msg.linear_acceleration.y:.2f}, {msg.linear_acceleration.z:.2f}')
        # Simple plot for IMU linear acceleration over time
        # This would require storing a history of values to plot over time
        # For now, just print to console.
        # A more advanced plot would use a circular buffer and update in real-time.
        # Example: plot linear_acceleration.z over time
        pass


def main(args=None):
    rclpy.init(args=args)
    sensor_data_viewer = SensorDataViewer()
    rclpy.spin(sensor_data_viewer)
    sensor_data_viewer.destroy_node()
    rclpy.shutdown()
    plt.close('all') # Close all matplotlib figures

if __name__ == '__main__':
    main()
