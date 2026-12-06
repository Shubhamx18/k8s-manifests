# Kubernetes Deployment rollout health review

A safe diagnostic lab complementing the existing `hands-on/pod-debugging-reference.md` and `kind-k8s/Notes and manifests/10_Kubernetes_Debugging.md`.

**Scope:** Inspect Deployment readiness and whether a Deployment controller has observed the latest generation. Nothing here applies manifests, modifies live objects, or restarts pods.

## Offline practice (no cluster needed)

```bash
python3 hands-on/rollout-health-review/scripts/summarize-deployments.py \
  hands-on/rollout-health-review/fixtures/sample-deployments.json
python3 -m unittest discover -s hands-on/rollout-health-review/tests -v
```

Expected sample classifications: `frontend` READY, `api` NOT_READY, `worker` RECONCILING.

## Read-only cluster inspection (requires an authorized cluster)

Check your context and target namespace first:

```bash
kubectl config current-context
kubectl get namespaces
bash hands-on/rollout-health-review/scripts/review-rollout.sh myspace
```

Replace `myspace` with your own namespace. The script only reads Deployment objects using `kubectl get`, then prints the resource name and replica counts. No object details or credential data are printed.

## Interpretation

- **READY:** observed generation is current and ready/available replicas meet desired replicas. This is a quick indicator, **not** proof of end-to-end service health.
- **NOT_READY:** some desired replicas are not currently ready or available. Inspect deployment conditions, pods and events.
- **RECONCILING:** controller has not reported observing the current Deployment generation. Check again before judging rollout progress.

Scaling to zero can legitimately report READY; inspect the desired replica count. Read `docs/rollout-review-checklist.md` before changing anything.
