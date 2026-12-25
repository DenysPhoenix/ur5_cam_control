import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from sensor_msgs.msg import Image
import cv2
from cv_bridge import CvBridge
import numpy as np

class ImageToPointNode(Node):
    def __init__(self):
        super().__init__("image_to_point_node")
        self.subscriber_ = self.create_subscription(Image, "image_raw", self.listener_callback, 10)
        self.publisher_ = self.create_publisher(Point, "/point", 10)
        self.point = None
        self.declare_parameter('square_size', 200)
        self.square_size = self.get_parameter('square_size').value

    def listener_callback(self, image_data):
        cv_image = np.zeros((512, 700, 3), np.uint8)
        if(self.point is not None):
            cv2.rectangle(cv_image, self.point, (self.point[0] + self.square_size, self.point[1]+self.square_size), (0, 255, 0), 3)
        cv2.imshow("camera", cv_image)
        cv2.waitKey(25)
        cv2.setMouseCallback("camera", self.draw_rectangle)

    def draw_rectangle(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            self.point = (x,y)
            msg = Point()
            msg.x = float(x)
            msg.y = float(y)
            msg.z = 0.0
            self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ImageToPointNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()