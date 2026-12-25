import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, Twist

class PointToCmdVelNode(Node):
    def __init__(self):
        super().__init__("point_to_cmd_vel_node")
        self.subscriber_ = self.create_subscription(Point, '/point', self.listener_callback, 10)
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.window_height = 512
        self.linear_x = 0.0
        self.timer = self.create_timer(0.5, self.timer_callback)
    
    def listener_callback(self, point_data):
        if point_data.y < self.window_height/2:
            self.linear_x = 1.0
        else: 
            self.linear_x = -1.0

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = self.linear_x
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = PointToCmdVelNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()