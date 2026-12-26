import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from sensor_msgs.msg import JointState
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class PointToUR5Trajectory(Node):
    def __init__(self):
        super().__init__('point_to_ur5_trajectory')
        self.point_subscriber_ = self.create_subscription(Point, '/point', self.point_listener_callback, 10)
        self.joint_subscriber_ = self.create_subscription(JointState, '/joint_states', self.joint_listener_callback, 10)
        self.publisher_ = self.create_publisher(JointTrajectory, '/scaled_joint_trajectory_controller/joint_trajectory', 10)
        self.window_height = 512

        self.joint_names = [
            'shoulder_pan_joint',
            'shoulder_lift_joint',
            'elbow_joint',
            'wrist_1_joint',
            'wrist_2_joint',
            'wrist_3_joint'
        ]
        self.current_positions = None


    def point_listener_callback(self, msg):
        
        positions = list(self.current_positions)
        if msg.y < self.window_height/2:
            positions[0] -= 0.5 # -0.5 rad 
        else:
            positions[0] += 0.5 # +0.5 rad 

        traj_msg = JointTrajectory()
        traj_msg.joint_names = self.joint_names
        traj_point = JointTrajectoryPoint()
        traj_point.positions = positions
        traj_point.time_from_start = Duration(sec=1, nanosec=0)
        traj_msg.points.append(traj_point)
        self.publisher_.publish(traj_msg)


    def joint_listener_callback(self, msg):
        pos_map = dict(zip(msg.name, msg.position))
        if all(name in pos_map for name in self.joint_names):
            self.current_positions = [pos_map[name] for name in self.joint_names]



def main(args=None):
    rclpy.init(args=args)
    node = PointToUR5Trajectory()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()