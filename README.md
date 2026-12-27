# ur5_cam_control

    Pakiet ROS 2 Jazzy (Ubuntu 24.04) do sterowania manipulatorem UR5 (oraz testowo `turtlesim` zamiast TurtleBot z powodów technicznych) na podstawie obrazu z kamery USB — z wyborem wejścia przez kliknięcie myszą lub detekcję znaczników ArUco.

    ## Struktura repozytorium

    ```text
    manipulator_ur5/
    ├── .dockerignore
    ├── README.md
    ├── docker/
    │   ├── Dockerfile
    │   ├── compose.yaml
    │   └── entrypoint.sh
    └── ros2_ws/
        └── src/
            └── ur5_cam_control/
                ├── launch/
                │   ├── aruco_cam.launch.py
                │   ├── aruco_ur5_cam_control.launch.py
                │   ├── turtlesim_cam.launch.py
                │   └── ur5_cam_control.launch.py
                └── ur5_cam_control/
                    └── ...
    ```

    ## Uruchomienie — UR5 (układ 3 terminali)

    Zachowaj ten sam `ROS_DOMAIN_ID` oraz `RMW_IMPLEMENTATION` we wszystkich terminalach i w kontenerze.

    ### Terminal 2 — URSim (najpierw)

    Uruchom symulator UR5 i poczekaj, aż kontroler w PolyScope będzie gotowy:

    ```bash
    ros2 run ur_client_library start_ursim.sh -m ur5
    ```

    ### Terminal 1 — Sterownik `ur_robot_driver`

    Po starcie URSim uruchom sterownik z aktywnym kontrolerem `scaled_joint_trajectory_controller`:

    ```bash
    source /opt/ros/jazzy/setup.bash
    ros2 launch ur_robot_driver ur_control.launch.py \
      ur_type:=ur5 \
      robot_ip:=192.168.56.101 \
      launch_rviz:=true
    ```

    ### Terminal 3 — Kontener Docker (`ur5_cam_control`)

    1. W PolyScope (URSim) włącz program **External Control**.
    2. Jeśli węzeł otwiera okno podglądu X11/Qt, zezwól lokalnym kontenerom na dostęp do ekranu:

       ```bash
       xhost +local:docker
       ```

    3. Uruchom **jeden** z poniższych wariantów wejścia:

       - **Opcja A — kliknięcie myszą w oknie kamery (`image_to_point_node`):**
         ```bash
         cd ~/projects/ros2/manipulator_ur5
         docker compose -f docker/compose.yaml run --rm ur5_cam_control \
           ros2 launch ur5_cam_control ur5_cam_control.launch.py
         ```

       - **Opcja B — detekcja markera ArUco (`aruco_to_point_node`):**
         ```bash
         cd ~/projects/ros2/manipulator_ur5
         docker compose -f docker/compose.yaml run --rm ur5_cam_control \
           ros2 launch ur5_cam_control aruco_ur5_cam_control.launch.py
         ```

    ## Budowanie obrazu Docker

    ```bash
    cd ~/projects/ros2/manipulator_ur5
    chmod +x docker/entrypoint.sh
    docker compose -f docker/compose.yaml build
    ```

    ### Uwaga: DNS w sieci uczelnianej / laboratoryjnej

    Jeśli podczas `docker compose build` pojawia się `Temporary failure resolving` lub `REFUSED` dla `archive.ubuntu.com` / `packages.ros.org`, zweryfikuj DNS w kontenerze (`docker run --rm --dns 1.1.1.1 alpine nslookup archive.ubuntu.com`) albo skonfiguruj działający DNS w `/etc/docker/daemon.json` i zrestartuj usługę `docker`.
