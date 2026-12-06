#!/usr/bin/env python3
"""Offline comparison of Service selectors with Pod labels in a JSON snapshot."""
import argparse
import json
from pathlib import Path


def review(doc):
    items = doc.get("items") if isinstance(doc, dict) else doc
    if not isinstance(items, list):
        raise ValueError("Expected an items list")
    pods = [x for x in items if isinstance(x, dict) and x.get("kind") == "Pod"]
    results = []
    for svc in items:
        if not isinstance(svc, dict) or svc.get("kind") != "Service":
            continue
        meta = svc.get("metadata") or {}
        name = meta.get("name", "<unnamed>")
        ns = meta.get("namespace", "default")
        selector = (svc.get("spec") or {}).get("selector") or {}
        if not isinstance(selector, dict) or not selector:
            results.append((ns, name, "NO_SELECTOR", 0))
            continue
        matches = 0
        for pod in pods:
            pm = pod.get("metadata") or {}
            if pm.get("namespace", "default") != ns:
                continue
            labels = pm.get("labels") or {}
            if all(labels.get(key) == value for key, value in selector.items()):
                matches += 1
        results.append((ns, name, "MATCH" if matches else "NO_MATCHING_PODS", matches))
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot")
    args = p.parse_args()
    try:
        data = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
        results = review(data)
    except (OSError, ValueError, TypeError) as exc:
        p.error(str(exc))
    for ns, name, status, count in results:
        print(f"{ns}/{name}: {status} ({count} pod(s))")
    return 1 if any(status == "NO_MATCHING_PODS" for _, _, status, _ in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
