import importlib.util
import json
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('resource_audit',p/'scripts/review_resources.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class ResourceTests(unittest.TestCase):
    def test_fixture(self):
        data=json.loads((p/'fixtures/deployments.json').read_text())
        self.assertEqual(m.review(data),[('demo-api','api','missing limits.cpu')])
    def test_empty(self):
        self.assertEqual(m.review({'items':[]}),[])
    def test_ignore_service(self):
        self.assertEqual(m.review([{'kind':'Service'}]),[])
    def test_none_resource(self):
        d={'kind':'Deployment','metadata':{'name':'x'},'spec':{'template':{'spec':{'containers':[{'name':'x'}]}}}}
        self.assertEqual(len(m.review([d])),4)
    def test_invalid(self):
        with self.assertRaises(ValueError):m.review({'items':{}})
if __name__=='__main__':unittest.main()
