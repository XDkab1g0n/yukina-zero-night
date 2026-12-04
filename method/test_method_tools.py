"""Regression checks for excerpt fidelity, limits, provenance and advisory scans."""
import contextlib
import importlib.util
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent

def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result

pack = module("build_context_pack")
prose = module("verify_prose")

class MethodToolsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source.md"
        self.spec = self.root / "spec.txt"
        self.out = self.root / "out"

    def prepare(self, source, selector="heading|Target"):
        self.source.write_text(source, encoding="utf-8")
        self.spec.write_text(f"source.md|{selector}|test\n", encoding="utf-8")

    def test_heading_keeps_children_conditions_and_ignores_fences(self):
        self.prepare("# Target\ncondition\n```md\n# Fake\n```\n## Child\nexception\n# Other\nexclude\n")
        parts, manifest = pack.build(self.spec, self.root)
        text = "".join(parts)
        self.assertIn("condition\n```md\n# Fake\n```\n## Child\nexception\n", text)
        self.assertNotIn("exclude", text)
        self.assertEqual(manifest["selections"][0]["end"], 7)

    def test_default_pack_has_no_size_limit(self):
        body = "# Target\n" + "雪" * 40000 + "\n"
        self.prepare(body)
        manifest = pack.write_pack(self.spec, self.out, self.root)
        self.assertEqual(len(manifest["outputs"]), 1)
        self.assertIsNone(manifest["max_bytes"])
        self.assertGreater((self.out / "context_pack_1.md").stat().st_size, 40000)
        self.assertIn(body, (self.out / "context_pack_1.md").read_text(encoding="utf-8"))
        self.assertEqual(pack.check_pack(self.out, self.root), [])

    def test_oversized_section_splits_and_retains_every_line(self):
        body = "# Target\n" + "".join(f"第 {i:04d} 行：" + "雪" * 40 + "\n" for i in range(1000))
        self.prepare(body)
        manifest = pack.write_pack(self.spec, self.out, self.root, max_bytes=40000)
        self.assertEqual(manifest["max_bytes"], 40000)
        self.assertGreater(len(manifest["outputs"]), 1)
        text = "".join((self.out / name).read_text(encoding="utf-8") for name in manifest["outputs"])
        for line in body.splitlines():
            self.assertEqual(text.count(line + "\n"), 1)
        for name, info in manifest["outputs"].items():
            self.assertLessEqual((self.out / name).stat().st_size, 40000)
            self.assertEqual((self.out / name).stat().st_size, info["bytes"])
        self.assertEqual(pack.check_pack(self.out, self.root), [])

    def test_source_and_excerpt_changes_detected(self):
        self.prepare("# Target\noriginal\n")
        pack.write_pack(self.spec, self.out, self.root)
        self.source.write_text("# Target\nchanged\n", encoding="utf-8")
        self.assertTrue(any("Changed source" in x for x in pack.check_pack(self.out, self.root)))
        (self.out / "context_pack_1.md").write_text("tampered", encoding="utf-8")
        self.assertTrue(any("changed excerpt" in x for x in pack.check_pack(self.out, self.root)))

    def test_missing_ambiguous_heading_bad_range_and_escape_fail(self):
        for source, selector in [("# Other\n", "heading|Target"),
                                 ("# Target\n# Target\n", "heading|Target"),
                                 ("one\n", "0|1"), ("one\n", "2|1")]:
            with self.subTest(selector=selector, source=source):
                self.prepare(source, selector)
                with self.assertRaises(ValueError):
                    pack.build(self.spec, self.root)
        self.spec.write_text("../outside.md|1|2|bad\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            pack.build(self.spec, self.root)

    def test_legacy_ranges_clamp_eof_and_preserve_blank_lines(self):
        self.prepare("first\n\nlast", "1|9999")
        parts, manifest = pack.build(self.spec, self.root)
        self.assertIn("first\n\nlast", "".join(parts))
        self.assertEqual(manifest["selections"][0]["end"], 3)

    def test_single_line_too_large_and_existing_output_fail_safely(self):
        self.prepare("# Target\n" + "雪" * 14000)
        with self.assertRaises(ValueError):
            pack.write_pack(self.spec, self.out, self.root, max_bytes=40000)
        self.assertFalse(self.out.exists())
        self.prepare("# Target\nokay\n")
        pack.write_pack(self.spec, self.out, self.root)
        before = (self.out / "context_pack_1.md").read_bytes()
        with self.assertRaises(ValueError):
            pack.write_pack(self.spec, self.out, self.root)
        self.assertEqual(before, (self.out / "context_pack_1.md").read_bytes())

    def test_cli_limit_and_invalid_values(self):
        self.prepare("# Target\n" + "line\n" * 1000)
        script = self.root / "method" / "build_context_pack.py"
        script.parent.mkdir()
        script.write_bytes((HERE / "build_context_pack.py").read_bytes())
        for limit in ("0", "-1"):
            result = subprocess.run([sys.executable, str(script), str(self.spec), str(self.out), "--max-bytes", limit], capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.out.exists())
        result = subprocess.run([sys.executable, str(script), str(self.spec), str(self.out), "--max-bytes", "1000"], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertGreater(len(list(self.out.glob("context_pack_*.md"))), 1)
        self.assertTrue(all(p.stat().st_size <= 1000 for p in self.out.glob("context_pack_*.md")))
        result = subprocess.run([sys.executable, str(script), str(self.spec), str(self.out), "--overwrite"], capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(list(self.out.glob("context_pack_*.md"))), 1)
        self.assertEqual(pack.check_pack(self.out, self.root), [])

    def test_regeneration_removes_only_stale_numbered_packs(self):
        self.prepare("# Target\n" + "line\n" * 1000)
        pack.write_pack(self.spec, self.out, self.root, max_bytes=1000)
        (self.out / "notes.md").write_text("keep", encoding="utf-8")
        self.prepare("# Target\nshort\n")
        pack.write_pack(self.spec, self.out, self.root, overwrite=True)
        self.assertEqual(len(list(self.out.glob("context_pack_*.md"))), 1)
        self.assertEqual((self.out / "notes.md").read_text(), "keep")
        self.assertEqual(pack.check_pack(self.out, self.root), [])

    def test_prose_phrases_are_advisory_and_invalid_encoding_fails(self):
        self.source.write_text("她嘴角微微上揚——那是她的回答。\n", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(prose.analyze(str(self.source)), 0)
        self.assertIn("閱讀提醒", output.getvalue())
        self.assertNotIn("FAIL", output.getvalue())
        self.source.write_bytes(b"\xff")
        result = subprocess.run([sys.executable, str(HERE / "verify_prose.py"), str(self.source)], capture_output=True)
        self.assertEqual(result.returncode, 2)

    def test_prose_self_repetition_hints_skip_props_numbers_and_dialogue(self):
        filler = ["走廊很安靜。"] * 25
        text = "\n".join([
            "助理的喉結猛地滾動了一下，站像截鋼樁。",
            "她把垂在身側的右手收回口袋。",
            "展櫃旁擺著防爆玻璃基準儀展櫃。",
            "他退了兩百公斤的距離。",
            "「我們安安靜靜地走。」",
            "倉橋的喉結劇烈滾動，倒下時像截被砍斷根部的木樁。",
            "她又把垂在身側的右手抬起來。",
            "防爆玻璃基準儀展櫃沒有破。",
            "他退了兩百公斤的距離。",
            "「我們安安靜靜地走。」",
            *filler,
            "雪奈慢慢地推開了窗戶。",
            *filler,
            "雪奈慢慢地推開了窗戶。",
        ]) + "\n"
        self.source.write_text(text, encoding="utf-8")
        lines = prose.body_lines(text)
        self.assertEqual([(p, nos) for p, _, nos in prose.repeated_body_reactions(lines)], [("喉結", [1, 6])])
        self.assertEqual(prose.repeated_simile_leads(lines), [("像截", [1, 6])])
        self.assertEqual(prose.near_repeated_phrases(lines), [("把垂在身側的右手", [2, 7])])
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(prose.analyze(str(self.source)), 0)
        self.assertIn("身體反應重複「喉結」後接「滾動」", output.getvalue())
        self.assertIn("近距離重複片語「把垂在身側的右手」", output.getvalue())
        self.assertNotIn("基準儀展櫃", output.getvalue())
        self.assertNotIn("推開了窗戶", output.getvalue())

    def test_git_dirty_source_flagged_and_no_stale_header(self):
        subprocess.run(["git", "-C", str(self.root), "init", "-q"], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.email", "test@example.com"], check=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.name", "Test"], check=True)
        self.prepare("# Target\nclean\n")
        subprocess.run(["git", "-C", str(self.root), "add", "source.md"], check=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", "init"], check=True)
        parts, manifest = pack.build(self.spec, self.root)
        self.assertEqual(manifest["dirty_sources"], [])
        self.assertNotIn("context_brief", "".join(parts))
        self.assertNotIn("dirty working tree", "".join(parts))
        self.source.write_text("# Target\nmodified\n", encoding="utf-8")
        parts, manifest = pack.build(self.spec, self.root)
        self.assertEqual(manifest["dirty_sources"], ["source.md"])
        self.assertIn("dirty working tree", "".join(parts))

    def test_prose_has_no_fixed_appearance_label_quotas(self):
        self.source.write_text("雙馬尾晃了五次，絕對領域不是配額項目，雙馬尾雙馬尾雙馬尾雙馬尾。\n", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(prose.analyze(str(self.source)), 0)
        self.assertNotIn("標籤「", output.getvalue())

if __name__ == "__main__":
    unittest.main()
