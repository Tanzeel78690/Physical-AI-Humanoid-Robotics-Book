# Quickstart Guide: Module 1: The Robotic Nervous System (ROS 2)

**Feature Branch**: `001-ros2-nervous-system`
**Created**: 2025-12-19

This guide will help you set up your development environment and get started with the code examples from Module 1 of the "Physical AI & Humanoid Robotics Book". Follow these steps to ensure a smooth learning experience.

## 1. Prerequisites

Before you begin, ensure you have the following:

-   **Operating System**: Ubuntu 22.04 LTS (Jammy Jellyfish). While ROS 2 Humble can run on other Linux distributions, Windows, or macOS, Ubuntu 22.04 LTS is the officially recommended and most stable platform for ROS 2 development.
-   **ROS 2 Humble Installation**: A full desktop installation of ROS 2 Humble Hawksbill. Follow the official ROS 2 documentation for installation:
    [https://docs.ros.org/en/humble/Installation.html](https://docs.ros.org/en/humble/Installation.html)
-   **Python 3**: Python 3.8+ (comes pre-installed with Ubuntu 22.04).
-   **Git**: Version control system to clone the repository.
    ```bash
    sudo apt update
    sudo apt install git
    ```
-   **Colcon**: ROS 2's build tool. It should be installed as part of the ROS 2 desktop installation, but you can confirm:
    ```bash
    sudo apt install python3-colcon-common-extensions
    ```

## 2. Clone the Repository

First, clone the book's repository to your local machine:

```bash
git clone https://github.com/your-org/your-repo-name.git # Replace with actual repo URL
cd your-repo-name
```

## 3. Create and Initialize Your ROS 2 Workspace

We recommend setting up a dedicated ROS 2 workspace for the module's examples.

```bash
# Navigate to the workspace directory (or create one)
mkdir -p ros2_ws/src
cd ros2_ws/src

# Link or copy the module's code examples into your workspace source directory
# (Assuming module code is in ../../book-code/module1-ros2-nervous-system-code)
ln -s ../../book-code/module1-ros2-nervous-system-code .

# Go back to the root of your workspace
cd ..

# Build your workspace
colcon build

# Source your workspace (add this to your .bashrc for persistence)
source install/setup.bash
```
**Note**: If you restart your terminal, you will need to `source install/setup.bash` again, or add it to your `~/.bashrc` file.

## 4. Running Your First Example (Talker-Listener)

After setting up your workspace, let's run a simple ROS 2 example.

### Open Terminal 1 (Publisher)

```bash
# Source your ROS 2 environment and workspace
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash

# Run the talker node
ros2 run my_python_pkg talker_node # Replace 'my_python_pkg' and 'talker_node' with actual names
```

### Open Terminal 2 (Subscriber)

```bash
# Source your ROS 2 environment and workspace
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash

# Run the listener node
ros2 run my_python_pkg listener_node # Replace 'my_python_pkg' and 'listener_node' with actual names
```

You should see messages being printed in Terminal 2, indicating successful communication between the ROS 2 nodes.

## 5. Next Steps

Proceed to the relevant chapters in Module 1 for detailed explanations and further examples.
