# Configuration

The initial CLI and worker read environment variables:

| Variable | Default | Meaning |
| --- | --- | --- |
| AQML_COMPUTE | cpu | Requested mode: cpu, gpu or hybrid |
| AQML_THREADS | Available CPU count | Positive CPU thread budget |

These settings are reported by the diagnostic commands. Training and GPU
acceleration are not implemented yet; settings do not allocate hardware.
