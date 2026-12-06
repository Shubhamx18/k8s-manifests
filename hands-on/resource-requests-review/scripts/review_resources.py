#!/usr/bin/env python3
"""Flag missing Kubernetes resource requests and limits offline."""
import argparse
import json
from pathlib import Path

def review(data):
    items=data.get('items',[]) if isinstance(data,dict) else data
    if not isinstance(items,list):raise ValueError('Expected an item list')
    findings=[]
    for item in items:
        if not isinstance(item,dict) or item.get('kind')!='Deployment':continue
        name=(item.get('metadata') or {}).get('name','<unnamed>')
        template=(((item.get('spec') or {}).get('template') or {}).get('spec') or {})
        for container in template.get('containers',[]):
            c=container.get('name','<unnamed>')
            resource=container.get('resources') or {}
            for typ in ('requests','limits'):
                values=resource.get(typ) or {}
                for measure in ('cpu','memory'):
                    if measure not in values:findings.append((name,c,f'missing {typ}.{measure}'))
    return findings

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('json_file')
    a=p.parse_args()
    try:issues=review(json.loads(Path(a.json_file).read_text()))
    except (OSError,ValueError,TypeError) as exc:p.error(str(exc))
    for deployment,c,reason in issues:print(f'{deployment}/{c}: {reason}')
    print(f'{len(issues)} finding(s)')
    return int(bool(issues))
if __name__=='__main__':raise SystemExit(main())
