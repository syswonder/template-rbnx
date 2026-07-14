# Runtime config accepted by the example greeting skill.
#
# This file documents the mapping passed as this package's `config:` value in
# robonix_manifest.yaml. An empty `config: {}` uses the default below.

config:
  # string enum, default: casual.
  # Greeting style used when the caller does not supply a style. Accepted
  # values are `formal`, `casual`, and `pirate`; any other value makes
  # CMD_INIT fail with a configuration error.
  default_style: casual
