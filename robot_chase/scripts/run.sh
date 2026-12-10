#!/usr/bin/env bash

echo "Building and source project..."

cd ~/ros2_ws && colcon build --packages-select robot_chase && source install/setup.bash

echo "Launching Robot Chase..."

ros2 launch robot_chase start_chase.launch.py