# Runtime config accepted by the example navigation service.
#
# This file documents the mapping passed as this package's `config:` value in
# robonix_manifest.yaml. It is documentation, not a runtime schema. Replace
# these example fields with the real planner's deployment-facing parameters
# when adapting this package.

config:
  # float, metres/second, default: 0.4.
  # Intended upper bound for commanded forward speed. The template planner is
  # a stub and records this value without commanding motion; a real planner
  # must apply the bound when producing chassis commands. Must be non-negative.
  max_linear: 0.4

  # float, metres, default: 0.3.
  # Position error at or below which a real planner may consider a navigation
  # goal reached. The template records this value but does not yet implement
  # goal checking. Must be non-negative and suitable for the robot footprint.
  goal_tolerance: 0.3
