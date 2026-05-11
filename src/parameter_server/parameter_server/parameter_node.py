import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult


class ParameterNode(Node):

    def __init__(self):
        super().__init__('parameter_node')

        # Declare parameters
        self.declare_parameter('robot_name', 'Robo1')
        self.declare_parameter('max_speed', 1.0)
        self.declare_parameter('loop_rate', 1)

        # Parameter callback
        self.add_on_set_parameters_callback(
            self.parameter_callback
        )

        # Timer
        self.timer = self.create_timer(
            1.0,
            self.print_parameters
        )

    def parameter_callback(self, params):

        for param in params:

            if param.name == 'max_speed':

                if param.value > 2.0:

                    self.get_logger().warn(
                        'max_speed cannot be > 2.0'
                    )

                    return SetParametersResult(
                        successful=False,
                        reason='max_speed too high'
                    )

        return SetParametersResult(
            successful=True
        )

    def print_parameters(self):

        robot_name = self.get_parameter(
            'robot_name'
        ).value

        max_speed = self.get_parameter(
            'max_speed'
        ).value

        loop_rate = self.get_parameter(
            'loop_rate'
        ).value

        self.get_logger().info(
            f'Robot: {robot_name} | '
            f'Max Speed: {max_speed} | '
            f'Loop Rate: {loop_rate}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = ParameterNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
