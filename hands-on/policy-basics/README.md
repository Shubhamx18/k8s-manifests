# Kubernetes policy basics

This lab isolates a demo namespace with a ResourceQuota, LimitRange and NetworkPolicy.

```bash
kubectl apply -f namespace.yaml
kubectl apply -f resource-quota.yaml
kubectl apply -f limit-range.yaml
kubectl apply -f network-policy.yaml
kubectl apply -f deployment.yaml
kubectl get resourcequota,limitrange,networkpolicy -n policy-lab
```

NetworkPolicy enforcement requires a compatible CNI. Applying the manifest alone does not guarantee filtering. Do not reuse this namespace name on a production cluster.

Cleanup only after confirming that the namespace belongs to this lab: `kubectl delete namespace policy-lab`.
