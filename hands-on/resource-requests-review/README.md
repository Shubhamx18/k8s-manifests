# Kubernetes resource request review (offline)

Review Kubernetes Deployment JSON snapshots for container resource requests and limits. This lab complements the existing rollout health lab and does not contact the cluster or apply manifests.

From this folder:
```bash
python3 scripts/review_resources.py fixtures/deployments.json
python3 -m unittest discover -s tests -v
```

The fixture is intentionally incomplete so findings can be practiced. It reports missing CPU/memory requests and limits by container name. The script reads JSON objects from a list, not raw YAML; use `kubectl get deployments -o json` only when you are authorized to inspect the cluster. Do not publish raw snapshots without reviewing sensitive metadata.
