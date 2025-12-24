from omni.isaac.core.controllers import BaseController
from omni.isaac.core.articulations import Articulation
from omni.isaac.core.utils.types import ArticulationAction
import numpy as np

class HumanoidController(BaseController):
    def __init__(self, name: str, robot: Articulation):
        super().__init__(name=name)
        self._robot = robot
        # Assuming a differential drive robot for basic movement
        # Joint indexes for the wheels
        self._left_wheel_joint_idx = self._robot.get_joint_index("left_wheel_joint")
        self._right_wheel_joint_idx = self._robot.get_joint_index("right_wheel_joint")
        
        self._wheel_radius = 0.1 # from URDF
        self._wheel_separation = 0.3 # from URDF

    def forward(self, linear_velocity: float, angular_velocity: float) -> ArticulationAction:
        # Convert linear and angular velocity to wheel velocities
        # v_right = (linear_velocity + angular_velocity * wheel_separation / 2) / wheel_radius
        # v_left = (linear_velocity - angular_velocity * wheel_separation / 2) / wheel_radius
        
        # Simplified for direct angular velocity control of continuous joints
        # If the URDF has Gazebo differential drive plugin, it handles this.
        # For direct control, we'd calculate target angular velocities for wheels.
        
        # Here, we'll just apply some arbitrary joint velocity for demonstration
        # For a more accurate differential drive, see omni.isaac.wheeled_robots.controllers.DifferentialController
        
        right_wheel_velocity = (linear_velocity + angular_velocity * self._wheel_separation / 2.0) / self._wheel_radius
        left_wheel_velocity = (linear_velocity - angular_velocity * self._wheel_separation / 2.0) / self._wheel_radius
        
        actions = ArticulationAction(
            joint_velocities=np.zeros(self._robot.num_dof),
            joint_indices=np.array([self._left_wheel_joint_idx, self._right_wheel_joint_idx])
        )
        actions.joint_velocities[0] = left_wheel_velocity
        actions.joint_velocities[1] = right_wheel_velocity
        
        return actions

if __name__ == "__main__":
    print("This is a controller module. It needs to be integrated with a simulation script.")
    print("Example usage:")
    print("  from omni.isaac.core.articulations import Articulation")
    print("  from HumanoidController import HumanoidController")
    print("  # Assuming 'robot' is an Articulation object loaded in Isaac Sim")
    print("  # my_controller = HumanoidController(name='humanoid_controller', robot=robot)")
    print("  # action = my_controller.forward(linear_velocity=0.5, angular_velocity=0.0)")
    print("  # robot.apply_action(action)")
