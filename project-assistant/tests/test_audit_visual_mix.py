from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "audit_visual_mix.py"


def load_visual_mix_module():
    if not SCRIPT_PATH.exists():
        raise AssertionError(f"missing visual mix audit script: {SCRIPT_PATH}")
    spec = importlib.util.spec_from_file_location("audit_visual_mix", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class AuditVisualMixTests(unittest.TestCase):
    def test_classifies_baoyu_exported_png_and_image2_raster(self) -> None:
        visual_mix = load_visual_mix_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            note.write_text(
                "\n".join(
                    [
                        "# Sample",
                        "![开篇概念图](assets/opening-concept.png)",
                        "![运行流程图](assets/runtime-flow@2x.png)",
                        "![未知外链](https://example.com/remote.png)",
                    ]
                ),
                encoding="utf-8",
            )
            (assets / "opening-concept.png").write_bytes(b"image2")
            (assets / "runtime-flow@2x.png").write_bytes(b"baoyu-png")
            (assets / "runtime-flow.svg").write_text("<svg></svg>", encoding="utf-8")

            report = visual_mix.audit_note(note)

        self.assertEqual(report["total_markdown_images"], 3)
        self.assertEqual(report["image2_raster"], 1)
        self.assertEqual(report["baoyu_diagram"], 1)
        self.assertEqual(report["unknown_or_external"], 1)
        self.assertEqual(report["image2_raster_ratio"], 0.5)
        self.assertEqual(report["baoyu_diagram_ratio"], 0.5)

    def test_warns_when_baoyu_dominates_image_dense_note(self) -> None:
        visual_mix = load_visual_mix_module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            assets = root / "assets"
            assets.mkdir()
            note = root / "note.md"
            image_lines = []
            for index in range(6):
                image_lines.append(f"![结构图 {index}](assets/flow-{index}@2x.png)")
                (assets / f"flow-{index}@2x.png").write_bytes(b"baoyu-png")
                (assets / f"flow-{index}.svg").write_text("<svg></svg>", encoding="utf-8")
            note.write_text("# Sample\n" + "\n".join(image_lines), encoding="utf-8")

            report = visual_mix.audit_note(note, min_image2_ratio=0.35)

        self.assertEqual(report["image2_raster"], 0)
        self.assertEqual(report["baoyu_diagram"], 6)
        self.assertIn("image2_raster_ratio_below_target", report["warnings"])


if __name__ == "__main__":
    unittest.main()
