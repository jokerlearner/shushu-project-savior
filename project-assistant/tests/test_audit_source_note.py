from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_source_note.py"
SPEC = importlib.util.spec_from_file_location("audit_source_note", SCRIPT_PATH)
audit = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(audit)


class AuditSourceNoteTests(unittest.TestCase):
    def test_code_block_budget_allows_source_depth_cluster_with_upper_bound(self) -> None:
        max_code_blocks = audit.DEFAULT_THRESHOLDS["code_blocks_max"]

        self.assertGreaterEqual(max_code_blocks, 10)
        self.assertLessEqual(max_code_blocks, 12)


if __name__ == "__main__":
    unittest.main()
