import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'ur5_cam_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ops',
    maintainer_email='denysdenysenko18@gmail.com',
    description='Camera-based control node and launch files for UR5 in ROS 2 Jazzy.',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'image_to_point_node = ur5_cam_control.image_to_point_node:main',
            'point_to_cmd_vel_node = ur5_cam_control.point_to_cmd_vel_node:main',
            'point_to_ur5_trajectory_node = ur5_cam_control.point_to_ur5_trajectory_node:main',
            'aruco_to_point_node = ur5_cam_control.aruco_to_point_node:main'
        ],
    },
)
