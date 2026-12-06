import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / 'scripts' / 'summarize-deployments.py'
spec = importlib.util.spec_from_file_location('deployment_summary', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def deployment(name='web', desired=2, ready=2, observed=1, generation=1):
    return {'kind': 'Deployment', 'metadata': {'name': name, 'generation': generation},
            'spec': {'replicas': desired}, 'status': {'observedGeneration': observed,
            'readyReplicas': ready, 'availableReplicas': ready}}


class DeploymentSummaryTests(unittest.TestCase):
    def test_ready(self):
        self.assertEqual(module.summarize(deployment())[0]['state'], 'READY')

    def test_unready(self):
        self.assertEqual(module.summarize(deployment(ready=1))[0]['state'], 'NOT_READY')

    def test_stale_generation(self):
        self.assertEqual(module.summarize(deployment(observed=1, generation=2))[0]['state'], 'RECONCILING')

    def test_empty_list(self):
        self.assertEqual(module.summarize({'kind': 'List', 'items': []}), [])

    def test_no_sensitive_annotations(self):
        data = deployment()
        data['metadata']['annotations'] = {'secret': 'do-not-display'}
        self.assertNotIn('do-not-display', str(module.summarize(data)))


if __name__ == '__main__':
    unittest.main()
