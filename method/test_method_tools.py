"""Regression checks for advisory prose scans."""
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

prose = module("verify_prose")

class MethodToolsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source.md"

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

    def test_prose_has_no_fixed_appearance_label_quotas(self):
        self.source.write_text("雙馬尾晃了五次，絕對領域不是配額項目，雙馬尾雙馬尾雙馬尾雙馬尾。\n", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(prose.analyze(str(self.source)), 0)
        self.assertNotIn("標籤「", output.getvalue())


if __name__ == "__main__":
    unittest.main()
