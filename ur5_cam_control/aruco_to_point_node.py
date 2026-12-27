import rclpy
from rclpy.node import Node
from cv_bridge import CvBridge
import cv2
from geometry_msgs.msg import Point
from sensor_msgs.msg import Image

class ArUcoToPointNode(Node):
    def __init__(self):
        super().__init__('aruco_to_point_node')
        self.subscriber_ = self.create_subscription(Image, 'image_raw', self.listener_callback, 10)
        self.publisher_ = self.create_publisher(Point, '/point', 10)
        self.point = None
        self.aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
        self.parameters = cv2.aruco.DetectorParameters()
        if hasattr(cv2.aruco, 'ArucoDetector'):
            self.detector = cv2.aruco.ArucoDetector(self.aruco_dict, self.parameters)
        else:
            self.detector = None

    def listener_callback(self, image_data):
        cv_image = CvBridge().imgmsg_to_cv2(image_data, 'bgr8')
        if cv_image is None or cv_image.size == 0:
            return
        gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
        if self.detector is not None:
            corners, ids, _ = self.detector.detectMarkers(gray)
        else:
            corners, ids, _ = cv2.aruco.detectMarkers(gray, self.aruco_dict)

        cv2.imshow("camera", cv_image)
        cv2.waitKey(25)

        #self.get_logger().info(f'img={cv_image.shape} dtype={cv_image.dtype} contig={cv_image.flags["C_CONTIGUOUS"]}')
        #self.get_logger().info(f'ids={None if ids is None else ids.flatten().tolist()}, rejected={len(_)}')
        if ids is not None:
            for corner, marker_id in zip(corners, ids.flatten()):
                if int(marker_id) == 0:
                    pts = corner[0]
                    point = Point()
                    point.x = float(pts[:, 0].mean())
                    point.y = float(pts[:, 1].mean())
                    self.publisher_.publish(point)
                    break

def main(args=None):
    rclpy.init(args=args)
    node = ArUcoToPointNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()