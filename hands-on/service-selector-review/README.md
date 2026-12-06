# Kubernetes Service selector review (4 February learning session)

This offline lab checks whether a Service's `spec.selector` matches any Pod labels in a JSON snapshot. It complements existing rollout-health and resource-request labs. No Kubernetes cluster is contacted and no manifests are applied.

```bash
python3 hands-on/service-selector-review/scripts/review_selectors.py hands-on/service-selector-review/fixtures/snapshot.json
python3 -m unittest discover -s hands-on/service-selector-review/tests -v
```

A selector matching a Pod does not guarantee ready endpoints: network, namespace, readiness gates, and EndpointSlice state must also be checked on a real cluster.
