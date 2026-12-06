#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo 'Usage: bash review-rollout.sh NAMESPACE' >&2
  exit 2
fi
namespace="$1"
command -v kubectl >/dev/null 2>&1 || { echo 'kubectl not found' >&2; exit 127; }
command -v python3 >/dev/null 2>&1 || { echo 'python3 not found' >&2; exit 127; }
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Read-only API GET; JSON is streamed without saving potentially sensitive annotations.
kubectl get deployments -n "$namespace" -o json | python3 "$script_dir/summarize-deployments.py" -
echo 'For additional evidence: kubectl describe deployment NAME -n NAMESPACE'
