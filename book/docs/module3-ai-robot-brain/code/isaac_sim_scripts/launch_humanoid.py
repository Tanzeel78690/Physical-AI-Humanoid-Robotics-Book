import omni.isaac.ros2_bridge as ros2_bridge
from omni.isaac.kit import SimulationApp

CONFIG = {"width": 1280, "height": 720, "headless": False}
kit = SimulationApp(CONFIG)

from omni.isaac.core import World
from omni.isaac.core.utils.nucleus import get_assets_root_path
from omni.isaac.core.utils.types import ArticulationAction
import os
import carb
import time
# from HumanoidController import HumanoidController # No longer needed for direct control
from nav2_humanoid_interface import main_isaac_sim_integrated # Import the integrated ROS 2 node
import rclpy

assets_root_path = get_assets_root_path()
if assets_root_path is None:
    carb.log_error("Could not find Isaac Sim assets folder, please make sure it is installed!")

URDF_PATH = "C:/Users/AL-KAREEM ENTERPRISE/tanzeel/book/docs/module3-ai-robot-brain/code/urdf_models/simple_humanoid.urdf"

# Start the world
my_world = World(stage_units_in_meters=1.0)
my_world.scene.add_default_ground_plane()

# Add the robot to the scene
from omni.isaac.urdf import _urdf
urdf_interface = _urdf.acquire_urdf_interface()
urdf_interface.parse_urdf(URDF_PATH)
prim_path = urdf_interface.import_robot(URDF_PATH, prim_path="/World/simple_humanoid", position=(0.0, 0.0, 0.5))

robot = my_world.scene.add_articulation(prim_path=prim_path, name="simple_humanoid_robot")
my_world.reset()

# Initialize the ROS 2 node for Nav2 interface
ros_node = main_isaac_sim_integrated(robot)

# Enable ROS 2 Bridge extension
ros2_bridge.acquire_ros2_bridge_interface()

# Simulation loop
# end_time = time.time() + 10 # No longer using time-based movement, will wait for cmd_vel
while kit.is_running():
    my_world.step(render=True)
    
    # Spin the ROS 2 node to process incoming messages (cmd_vel)
    rclpy.spin_once(ros_node, timeout_sec=0)
    
    # Apply movement based on received cmd_vel
    ros_node.update_robot_movement()

ros_node.destroy_node()
rclpy.shutdown()
kit.close()

