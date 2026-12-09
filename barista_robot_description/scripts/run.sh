#!/usr/bin/env bash

echo "Building and source project..."

cd ~/ros2_ws && colcon build && source install/setup.bash

echo "Launching project..."

# ros2 launch barista_robot_description barista_urdf.launch.py
# ros2 launch barista_robot_description barista_xacro.launch.py
ros2 launch barista_robot_description barista_two_robots.launch.py