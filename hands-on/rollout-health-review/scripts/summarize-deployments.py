#!/usr/bin/env python3
"""Summarize Deployment readiness from kubectl JSON; never print env or secrets."""
import argparse
import json
import sys
from pathlib import Path


def summarize(data):
    if not isinstance(data, dict):
        raise ValueError('Expected a Kubernetes JSON object')
    if data.get('kind') == 'Deployment':
        items = [data]
    elif data.get('kind') == 'List' or data.get('kind') == 'DeploymentList':
        items = data.get('items', [])
    else:
        raise ValueError('Expected Deployment or DeploymentList/List JSON')
    if not isinstance(items, list):
        raise ValueError('items must be a list')
    rows = []
    for item in items:
        if not isinstance(item, dict) or item.get('kind') not in (None, 'Deployment'):
            continue
        metadata = item.get('metadata') or {}
        spec = item.get('spec') or {}
        status = item.get('status') or {}
        desired = spec.get('replicas', 1)
        if desired is None:
            desired = 1
        ready = status.get('readyReplicas') or 0
        available = status.get('availableReplicas') or 0
        observed = status.get('observedGeneration') or 0
        generation = metadata.get('generation') or 0
        fresh = observed >= generation
        if not fresh:
            state = 'RECONCILING'
        elif ready < desired or available < desired:
            state = 'NOT_READY'
        else:
            state = 'READY'
        rows.append({
            'namespace': str(metadata.get('namespace') or 'default'),
            'name': str(metadata.get('name') or '<unnamed>'),
            'ready': ready,
            'available': available,
            'desired': desired,
            'state': state,
        })
    return sorted(rows, key=lambda row: (row['namespace'], row['name']))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('deployment_json', help='File from kubectl get deploy -o json, or - for stdin')
    args = p.parse_args()
    try:
        data = json.load(sys.stdin) if args.deployment_json == '-' else json.loads(Path(args.deployment_json).read_text(encoding='utf-8'))
        rows = summarize(data)
    except (OSError, ValueError, json.JSONDecodeError, TypeError) as e:
        p.exit(2, f'Could not summarize deployment JSON: {e}\n')
    print('Namespace  Deployment  Ready  Available  Status')
    for r in rows:
        print(f"{r['namespace']}  {r['name']}  {r['ready']}/{r['desired']}  {r['available']}/{r['desired']}  {r['state']}")
    print(f'Deployments reviewed: {len(rows)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
