# Request and limit review

- `requests.cpu` and `requests.memory` influence scheduling and baseline resource allocation.
- `limits.cpu` constrains CPU usage; `limits.memory` can cause OOM kills when exceeded.
- Missing settings aren't automatically failures: check namespace defaults (LimitRange), actual workload usage, and operational requirements.
- Inspect rollout health and resource metrics before selecting values.

This script does **not** calculate recommended values or change Kubernetes resources. Cluster defaults and admission policies are not reflected in a basic exported spec.
