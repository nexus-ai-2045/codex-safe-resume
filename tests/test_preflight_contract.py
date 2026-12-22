"""公開向けの主要文書が欠けたり空になったりしないことを確かめる。"""
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class PreflightContract(unittest.TestCase):
    def test_documents(self):
        for name in ('README.md','SECURITY.md','CONTRIBUTING.md','PREFLIGHT.md','docs/開発と検証.md'):
            data=(ROOT/name).read_text(encoding='utf-8')
            self.assertGreater(len(data),100,name)
if __name__=='__main__':unittest.main()
