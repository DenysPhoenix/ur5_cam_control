from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    use_camera = LaunchConfiguration("use_camera")
    use_sim_turtle = LaunchConfiguration("use_sim_turtle")
    camera_package = LaunchConfiguration("camera_package")
    camera_node = LaunchConfiguration("camera_node")

    return LaunchDescription([
        DeclareLaunchArgument(
            "use_camera",
            default_value="true",
            description="Launch camera driver node (set false if replaying a rosbag)",
        ),
        DeclareLaunchArgument(
            "use_sim_turtle",
            default_value="true",
            description="Launch turtlesim as temporary surrogate for TurtleBot",
        ),
        DeclareLaunchArgument(
            "camera_package",
            default_value="usb_cam",
            description="Package providing the camera driver node",
        ),
        DeclareLaunchArgument(
            "camera_node",
            default_value="usb_cam_node_exe",
            description="Executable name of the camera driver node",
        ),
        Node(
            package=camera_package,
            executable=camera_node,
            name="camera_driver",
            output="screen",
            condition=IfCondition(use_camera),
        ),
        Node(
            package="turtlesim",
            executable="turtlesim_node",
            name="turtlesim",
            output="screen",
            condition=IfCondition(use_sim_turtle),
        ),
        Node(
            package="ur5_cam_control",
            executable="image_to_point_node",
            name="image_to_point_node",
            output="screen",
        ),
        Node(
            package="ur5_cam_control",
            executable="point_to_cmd_vel_node",
            name="point_to_cmd_vel_node",
            output="screen",
        ),
    ])