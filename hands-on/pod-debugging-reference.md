# Kubernetes Pod Debugging

| Command | Purpose |
|---|---|
| kubectl get pods -A | List all pods |
| kubectl describe pod POD_NAME | Inspect pod details |
| kubectl logs POD_NAME | View container logs |
| kubectl logs POD_NAME --previous | View previous container logs |
| kubectl get events | Inspect cluster events |
| kubectl get nodes | Check node status |
