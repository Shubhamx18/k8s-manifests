# Service discovery troubleshooting

1. Check that the Service and intended Pods are in the same namespace.
2. Check Service selectors against Pod labels with `kubectl get pods --show-labels -n NAMESPACE`.
3. Check `kubectl describe service SERVICE -n NAMESPACE` and EndpointSlices with `kubectl get endpointslices -n NAMESPACE`.
4. Check the Pod readiness status and port/targetPort configurations.
5. Do not change a selector without reviewing which workloads it might route traffic to.

The offline tool checks **selector matching only**. It does not determine pod readiness or check live cluster resources.
