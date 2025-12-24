# Unity for Human-Robot Interaction and Visualization

Unity provides a powerful platform for creating high-fidelity 3D visualizations and interactive human-robot interfaces. This chapter guides you through setting up Unity to visualize your Gazebo-simulated humanoid robot and interact with its state in real-time via ROS 2.

## Unity Project Setup

To begin, you need to set up a Unity project and integrate it with ROS 2.

1.  **Create a New Unity Project**:
    Launch Unity Hub and create a new 3D project. Name it `HumanoidViewer` (or similar) within your `book/docs/module2-digital-twin/code/unity_projects/` directory.

2.  **Install ROS-Unity Integration Packages**:
    The primary way Unity communicates with ROS 2 is through packages like `Unity.Robotics.ROSTCPConnector` and `Unity.Robotics.ROSGeometry`. These are available via the Unity Package Manager.
    -   In Unity, go to `Window > Package Manager`.
    -   Click the `+` icon and select `Add package from git URL...`.
    -   Add `https://github.com/Unity-Technologies/ROS-TCP-Connector.git` and any other required ROS-Unity packages.

3.  **Basic Scene Setup**:
    Create a new 3D Scene (e.g., `MainScene`) in your Unity project. Add a directional light and a simple plane as a ground. Import your robot's visual assets (e.g., meshes corresponding to your URDF links) and arrange them to form the robot's structure.

## Bridging Unity ↔ ROS 2

The `ROSConnection` component from `ROS-TCP-Connector` establishes the bridge between your Unity application and the ROS 2 environment.

1.  **Add ROSConnection to Scene**:
    Create an empty GameObject in your Unity scene (e.g., `ROS Manager`) and add the `ROSConnection` script component to it.
    Configure the `ROS IP Address` (usually your ROS 2 machine's IP) and `ROS Port` (default 10000).

2.  **Subscribe to Robot State**:
    The Gazebo simulation publishes the robot's joint states via ROS 2 topics. Unity will subscribe to these topics to update the visual model.

    Here's an example C# script (`Ros2JointStateSubscriber.cs`) that subscribes to `/joint_states` and updates the rotation of corresponding Unity GameObjects:

    ```csharp
    // book/docs/module2-digital-twin/code/unity_projects/HumanoidViewer/Assets/Scripts/Ros2JointStateSubscriber.cs
    using UnityEngine;
    using Unity.Robotics.ROSTCPConnector;
    using RosMessageTypes.Sensor; // Assuming sensor_msgs/JointState

    public class Ros2JointStateSubscriber : MonoBehaviour
    {
        ROSConnection ros;
        public string jointStateTopic = "/joint_states";
        // Public fields to map joint names to Unity GameObjects
        public string[] jointNames;
        public GameObject[] jointGameObjects; // Corresponding GameObjects for each joint

        void Start()
        {
            ros = ROSConnection.GetOrCreateInstance();
            ros.Subscribe<JointStateMsg>(jointStateTopic, ReceiveJointState);
        }

        void ReceiveJointState(JointStateMsg jointState)
        {
            for (int i = 0; i < jointState.name.Length; i++)
            {
                string receivedJointName = jointState.name[i];
                float receivedPosition = (float)jointState.position[i];

                for (int j = 0; j < jointNames.Length; j++)
                {
                    if (jointNames[j] == receivedJointName && jointGameObjects[j] != null)
                    {
                        // Simple rotation for visualization.
                        // In a full implementation, you would map this to specific joint axes
                        // and potentially apply inverse kinematics for more complex robots.
                        jointGameObjects[j].transform.localRotation = Quaternion.Euler(0, 0, receivedPosition * Mathf.Rad2Deg);
                        break;
                    }
                }
            }
        }
    }
    ```

    Attach this script to an empty GameObject in your scene (e.g., `RobotController`). In the Inspector, you would then map the `jointNames` array to the names from your URDF and `jointGameObjects` to the actual 3D models representing those joints.

## Running the Visualization

1.  **Start Gazebo Simulation**:
    Ensure your Gazebo simulation with the humanoid robot is running and publishing `/joint_states`.
    ```bash
    source install/setup.bash
    ros2 launch humanoid_robot_gazebo basic_humanoid.launch.py
    ```

2.  **Run Unity Scene**:
    With the ROS 2 connection established in Unity, enter Play Mode. You should now see your humanoid robot in Unity mirroring the movements and state of its Gazebo counterpart.

This real-time synchronization forms the basis of the digital twin visualization, allowing for rich human-robot interaction experiences.
