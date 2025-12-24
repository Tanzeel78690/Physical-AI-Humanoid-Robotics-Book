cmake_minimum_required(VERSION 3.8)
project(robot_vla_msgs)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "action/NavigateToPose.action"
  "action/PickObject.action"
  "action/PlaceObject.action"
  "action/DetectObject.action"
  DEPENDENCIES geometry_msgs sensor_msgs
)

ament_export_dependencies(geometry_msgs sensor_msgs)

ament_package()
