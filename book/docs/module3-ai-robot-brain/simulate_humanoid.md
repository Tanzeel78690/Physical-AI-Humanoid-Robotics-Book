# Simulating Humanoids in Isaac Sim

This chapter guides you through the process of setting up and simulating a humanoid robot in NVIDIA Isaac Sim, leveraging its photorealistic rendering and GPU-accelerated physics engine.

## 1. Humanoid URDF Model

We'll start by defining a simple humanoid-like robot using a URDF (Unified Robot Description Format) file. For simplicity, our "humanoid" will be a wheeled robot capable of basic locomotion, which can later be extended with more complex bipedal features.

The URDF file (`simple_humanoid.urdf`) defines the robot's links (body parts) and joints (connections), as well as visual, collision, and inertial properties.

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- ... (content of book/docs/module3-ai-robot-brain/code/urdf_models/simple_humanoid.urdf) ... -->
</robot>
```
*(Note: Full URDF content is in `book/docs/module3-ai-robot-brain/code/urdf_models/simple_humanoid.urdf`)*

## 2. Launching the Simulation

To bring our humanoid into the Isaac Sim environment, we use a Python script (`launch_humanoid.py`) that initializes the simulation, loads the URDF, and adds it to the scene.

```python
from omni.isaac.kit import SimulationApp
# ... (rest of the script) ...
from HumanoidController import HumanoidController

CONFIG = {"width": 1280, "height": 720, "headless": False}
kit = SimulationApp(CONFIG)

# ... (rest of launch_humanoid.py content) ...

kit.close()
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/launch_humanoid.py`)*

## 3. Basic Movement Control

To demonstrate basic interaction with our simulated humanoid, we implement a simple controller (`humanoid_controller.py`). This controller translates desired linear and angular velocities into commands for the robot's joints.

```python
from omni.isaac.core.controllers import BaseController
# ... (rest of the script) ...

class HumanoidController(BaseController):
    def __init__(self, name: str, robot: Articulation):
        # ... (controller initialization) ...

    def forward(self, linear_velocity: float, angular_velocity: float) -> ArticulationAction:
        # ... (movement calculation) ...
        return actions

if __name__ == "__main__":
    print("This is a controller module. It needs to be integrated with a simulation script.")
```
*(Note: Full script content is in `book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/humanoid_controller.py`)*

The `launch_humanoid.py` script then integrates this controller to make the robot move forward and turn within the simulation for a brief period. This showcases how to programmatically control your robot in Isaac Sim.

## Running the Example

1.  Ensure Isaac Sim is installed and configured.
2.  Navigate to the `book/docs/module3-ai-robot-brain/code/isaac_sim_scripts/` directory.
3.  Execute the launch script:
    ```bash
    python launch_humanoid.py
    ```
    You should see the Isaac Sim GUI open with your humanoid robot, which will perform a short movement sequence.

This foundational step prepares you for more advanced topics in perception and navigation.