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
        // Debug.Log($"Received JointState: {jointState.name.Length} joints");

        // Assuming jointNames and jointGameObjects are mapped correctly in the Inspector
        for (int i = 0; i < jointState.name.Length; i++)
        {
            string receivedJointName = jointState.name[i];
            float receivedPosition = (float)jointState.position[i];

            for (int j = 0; j < jointNames.Length; j++)
            {
                if (jointNames[j] == receivedJointName && jointGameObjects[j] != null)
                {
                    // Simple rotation for visualization. Adjust as needed for specific robot kinematics.
                    // This example assumes a single axis rotation.
                    // More complex robots might require specific axis and offset calculations.
                    jointGameObjects[j].transform.localRotation = Quaternion.Euler(0, 0, receivedPosition * Mathf.Rad2Deg);
                    break;
                }
            }
        }
    }
}
