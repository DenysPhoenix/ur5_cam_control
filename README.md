# ur5_cam_control

Pakiet ROS 2 (Jazzy) do sterowania robotem na podstawie kliknięcia w oknie kamery (`image_to_point_node` -> `point_to_cmd_vel_node`). 

## Budowanie i uruchomienie (test z turtlesim)
```bash
source /opt/ros/jazzy/setup.bash
colcon build --packages-select ur5_cam_control --symlink-install
source install/setup.bash

# 1. Kamera
ros2 run usb_cam usb_cam_node_exe

# 2. Symulator (tymczasowy zamiennik TurtleBota)
ros2 run turtlesim turtlesim_node

# 3. Własne węzły
ros2 run ur5_cam_control image_to_point_node
ros2 run ur5_cam_control point_to_cmd_vel_node


# Uruchomienie przez plik launch (zalecane)
ros2 launch ur5_cam_control cam_control.launch.py
