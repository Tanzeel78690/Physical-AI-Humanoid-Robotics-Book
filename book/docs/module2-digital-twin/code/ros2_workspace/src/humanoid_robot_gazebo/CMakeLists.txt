cmake_minimum_required(VERSION 3.8)
project(humanoid_robot_gazebo)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(ros_ign_gazebo_ros_package REQUIRED)
find_package(robot_state_publisher REQUIRED)
find_package(joint_state_publisher_gui REQUIRED)
find_package(xacro REQUIRED)

# Install launch files
install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# Install URDF files
install(
  DIRECTORY urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()