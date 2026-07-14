# Runtime config accepted by the mock chassis primitive.
#
# This file documents the mapping passed as this package's `config:` value in
# robonix_manifest.yaml. It is documentation for deployers and tooling; the
# provider continues to parse and validate the values in its own code.

config:
  # string, default: odom.
  # Parent coordinate frame written to nav_msgs/Odometry messages.
  # The complete robot URDF/TF tree must connect this frame to base_frame, and
  # only one component should own the dynamic odom -> base transform.
  odom_frame: odom

  # string, default: base_link.
  # Child coordinate frame written to nav_msgs/Odometry messages. Consumers
  # such as Mapping and Navigation must use the same robot base frame.
  base_frame: base_link

  # float, Hz, default: 20.0.
  # Frequency of the simulated odometry publisher. Values must be greater than
  # zero; very high rates increase CPU and ROS middleware traffic.
  odom_rate_hz: 20.0

  # float, metres, default: 0.0.
  # Test-only autonomous circular motion radius. Zero keeps the mock robot
  # stationary until /cmd_vel is received. A positive value makes the example
  # generate continuous motion and must not be copied to a physical chassis.
  circle_radius_m: 0.0
