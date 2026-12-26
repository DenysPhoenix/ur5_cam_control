from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam',
            output='screen',
        ),
        Node(
            package='ur5_cam_control',
            executable='image_to_point_node',
            name='image_to_point',
            output='screen',
        ),
        Node(
            package='ur5_cam_control',
            executable='point_to_ur5_trajectory_node',
            name='point_to_ur5_trajectory',
            output='screen',
        ),
    ])