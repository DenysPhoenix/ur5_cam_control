# ur5_cam_control

Pakiet ROS 2 (Jazzy) do sterowania na podstawie kliknięcia w oknie kamery (`image_to_point_node`). Obsługuje zarówno test w `turtlesim`, jak i sterowanie manipulatorem UR5 w URSim (`point_to_ur5_trajectory_node`).

## Wymagania wstępne (URSim + ROS 2 Jazzy)

- Zainstalowane pakiety `ur-robot-driver` oraz `usb-cam` dla ROS 2 Jazzy:

```bash
sudo apt install ros-jazzy-ur-robot-driver ros-jazzy-usb-cam
```

- Uruchomiony symulator URSim (Docker) dla modelu **UR5**:

```bash
ros2 run ur_client_library start_ursim.sh -m ur5
```

- Panel PolyScope w przeglądarce (np. `http://192.168.56.101:6080/vnc.html` — adres dopasuj do swojej konfiguracji sieciowej).
- Sterownik robota uruchomiony w osobnym terminalu (podmień `robot_ip` na swój):

```bash
ros2 launch ur_robot_driver ur_control.launch.py ur_type:=ur5 robot_ip:=192.168.56.101 launch_rviz:=true
```

## Pliki launch

W katalogu `launch/` znajdują się dwa pliki startowe:

- `turtlesim_cam.launch.py` — uruchamia kamerę (`usb_cam`), konwersję obrazu na punkt (`image_to_point_node`), `turtlesim` oraz węzeł sterujący żółwiem.
- `ur5_cam.launch.py` — uruchamia kamerę, konwersję obrazu na punkt oraz `point_to_ur5_trajectory_node` (publikuje `trajectory_msgs/msg/JointTrajectory` bezpośrednio na `/scaled_joint_trajectory_controller/joint_trajectory`).

## Budowanie

```bash
source /opt/ros/jazzy/setup.bash
cd ~/projects/ros2/manipulator_ur5/ros2_ws
colcon build --packages-select ur5_cam_control --symlink-install
source install/setup.bash
```

## Uruchomienie — test z turtlesim

```bash
ros2 launch ur5_cam_control turtlesim_cam.launch.py
```

Ręczne uruchomienie poszczególnych węzłów (opcjonalnie):

```bash
ros2 run usb_cam usb_cam_node_exe
ros2 run turtlesim turtlesim_node
ros2 run ur5_cam_control image_to_point_node
```

## Uruchomienie — UR5 (URSim + ROS 2 Jazzy)

1. Uruchom symulator URSim oraz sterownik `ur_control.launch.py` z aktywnym kontrolerem `scaled_joint_trajectory_controller`.
2. W PolyScope (URSim) włącz program **External Control**
3. W osobnym terminalu uruchom:

```bash
source /opt/ros/jazzy/setup.bash
cd ~/projects/ros2/manipulator_ur5/ros2_ws
source install/setup.bash
ros2 launch ur5_cam_control ur5_cam.launch.py
```

Węzeł `point_to_ur5_trajectory_node` wysyła wiadomości `trajectory_msgs/msg/JointTrajectory` bezpośrednio na temat `/scaled_joint_trajectory_controller/joint_trajectory`.