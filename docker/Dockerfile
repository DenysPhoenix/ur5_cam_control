FROM ros:jazzy-ros-base

ENV DEBIAN_FRONTEND=noninteractive
ENV ROS_WS=/ros2_ws

SHELL ["/bin/bash", "-c"]

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-colcon-common-extensions \
    python3-opencv \
    ros-jazzy-cv-bridge \
    ros-jazzy-geometry-msgs \
    ros-jazzy-sensor-msgs \
    ros-jazzy-usb-cam \
    ros-jazzy-ur-robot-driver \
    && rm -rf /var/lib/apt/lists/*

WORKDIR ${ROS_WS}
COPY . ${ROS_WS}/src/ur5_cam_control

RUN source /opt/ros/jazzy/setup.bash \
    && colcon build --packages-select ur5_cam_control --symlink-install

COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["ros2", "launch", "ur5_cam_control", "aruco_cam.launch.py"]
