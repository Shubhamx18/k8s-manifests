# Deployment rollout review checklist

## Preflight

- [ ] Correct `kubectl` context confirmed, including cluster and credentials.
- [ ] Namespace is correct (not a production namespace by mistake).
- [ ] Intended Deployment and desired replicas identified.
- [ ] Configuration changes were reviewed in Git before deployment.

## Inspect only

```bash
kubectl get deployments -n NAMESPACE
kubectl describe deployment DEPLOYMENT -n NAMESPACE
kubectl get pods -n NAMESPACE -o wide
kubectl get events -n NAMESPACE --sort-by=.metadata.creationTimestamp
kubectl rollout status deployment/DEPLOYMENT -n NAMESPACE --timeout=30s
```

`kubectl rollout status` observes progress; a timeout is diagnostic, not a reason to force a rollout. Avoid exporting full Pod manifests or Secret objects into public logs.

## Decisions

| Finding | Next diagnostic step |
| --- | --- |
| Fewer ready than desired replicas | Inspect pod conditions and recent events |
| Desired revision not observed | Recheck Deployment generation and controller status |
| Image pull failure | Verify image name, tag, registry access and pull secrets |
| Pods ready but traffic failing | Check Service selectors, EndpointSlices and Ingress |
| Desired replicas are zero | Confirm scaling intent; do not mistake this for user-facing availability |

**Record actual observations:** namespace, Deployment, current/observed generation, desired/ready/available replica counts, reviewer and outcome. Do not invent a successful rollout.
