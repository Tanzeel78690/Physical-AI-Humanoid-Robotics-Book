import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from omni.isaac.core.articulations import Articulation
from omni.isaac.core import World
import numpy as np

class Nav2HumanoidInterface(Node):
    def __init__(self, robot: Articulation):
        super().__init__('nav2_humanoid_interface')
        self._robot = robot
        self.cmd_vel_subscriber = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.cmd_vel_callback,
            10
        )
        self.cmd_vel_subscriber  # prevent unused variable warning
        self.get_logger().info('Nav2HumanoidInterface node has been started, subscribing to /cmd_vel.')

        self._linear_vel = 0.0
        self._angular_vel = 0.0
        
        # Assuming a differential drive robot
        self._left_wheel_joint_idx = self._robot.get_joint_index("left_wheel_joint")
        self._right_wheel_joint_idx = self._robot.get_joint_index("right_wheel_joint")
        self._wheel_radius = 0.1 # from URDF
        self._wheel_separation = 0.3 # from URDF

    def cmd_vel_callback(self, msg: Twist):
        self._linear_vel = msg.linear.x
        self._angular_vel = msg.angular.z
        self.get_logger().debug(f'Received cmd_vel: linear={self._linear_vel:.2f}, angular={self._angular_vel:.2f}')

    def update_robot_movement(self):
        # Convert linear and angular velocity to wheel velocities
        right_wheel_velocity = (self._linear_vel + self._angular_vel * self._wheel_separation / 2.0) / self._wheel_radius
        left_wheel_velocity = (self._linear_vel - self._angular_vel * self._wheel_separation / 2.0) / self._wheel_radius
        
        # Apply these velocities to the robot's wheels
        actions = ArticulationAction(
            joint_velocities=np.zeros(self._robot.num_dof),
            joint_indices=np.array([self._left_wheel_joint_idx, self._right_wheel_joint_idx])
        )
        actions.joint_velocities[0] = left_wheel_velocity
        actions.joint_velocities[1] = right_wheel_velocity
        
        self._robot.apply_action(actions)

def main_isaac_sim_integrated(robot_articulation: Articulation):
    """
    This function is designed to be called from within the Isaac Sim script
    to run the ROS 2 node in the same process.
    """
    rclpy.init()
    node = Nav2HumanoidInterface(robot_articulation)
    return node

# Example of how it would run standalone (for testing outside Isaac Sim, but not the primary use case)
if __name__ == '__main__':
    # This part would typically be run by the Isaac Sim app or a ROS 2 launch file
    # For standalone testing, you'd need a mock robot or a full Isaac Sim environment setup.
    print("This node is designed to be integrated into the Isaac Sim environment.")
    print("Please run it via the Isaac Sim launch script (e.g., launch_humanoid.py).")

    # Example setup for running within Isaac Sim (conceptual)
    # from omni.isaac.kit import SimulationApp
    # kit = SimulationApp({"headless": False})
    # from omni.isaac.core import World
    # my_world = World(stage_units_in_meters=1.0)
    # robot = my_world.scene.add_articulation(...)
    # my_world.reset()
    # ros_node = main_isaac_sim_integrated(robot)
    # while kit.is_running():
    #     my_world.step(render=True)
    #     rclpy.spin_once(ros_node, timeout_sec=0)
    # ros_node.destroy_node()
    # rclpy.shutdown()
    # kit.close()
