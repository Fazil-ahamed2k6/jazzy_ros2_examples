#!/usr/bin/env python3

"""
Description:
    This ROS 2 node subscribes to messages published on
    /py_example_topic and displays them on the terminal.

-------
Subscription Topics:
    /py_example_topic - std_msgs/String

-------
Publishing Topics:
    None

-------
Author: Fazil
"""

import rclpy
from rclpy.node import Node

from std_msgs.msg import String


class MinimalPySubscriber(Node):
    """Create a minimal subscriber node."""

    def __init__(self):
        """Create a custom node class for subscribing messages."""

        # Initialize the node with a name
        super().__init__('minimal_py_subscriber')

        # Create a subscriber
        self.subscription = self.create_subscription(
            String,
            '/py_example_topic',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        """Process received messages."""

        self.get_logger().info(
            'I heard: "%s"' % msg.data
        )


def main(args=None):
    """Main function to start the ROS 2 node."""

    rclpy.init(args=args)

    # Create an instance of the subscriber node
    minimal_py_subscriber = MinimalPySubscriber()

    # Keep the node running
    rclpy.spin(minimal_py_subscriber)

    # Destroy the node explicitly
    minimal_py_subscriber.destroy_node()

    # Shutdown ROS 2 communication
    rclpy.shutdown()


if __name__ == '__main__':
    main()