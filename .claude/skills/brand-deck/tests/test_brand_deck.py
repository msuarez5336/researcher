#!/usr/bin/env python3
"""Plant one bad habit at a time in a small deck and check the lint names it (and stays quiet on a
clean deck). Needs python-pptx, unlike the scripts. Run from the repo root:

    python3 .claude/skills/brand-deck/tests/test_brand_deck.py
"""
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
sys.dont_write_bytecode = True
from deck_lint import Lint  # noqa: E402

from pptx import Presentation  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.enum.dml import MSO_THEME_COLOR as TC  # noqa: E402
from pptx.enum.shapes import MSO_SHAPE as M  # noqa: E402
from pptx.util import Inches as I, Pt  # noqa: E402

BUILD = {}
exec(re.search(r"```python\n(.*?)```", (HERE.parent / "references/build.md").read_text(), re.S).group(1), BUILD)


def box(s, x, y, w, h, kind=M.RECTANGLE, text=""):
    b = s.shapes.add_shape(kind, I(x), I(y), I(w), I(h))
    b.fill.solid()
    b.fill.fore_color.theme_color = TC.ACCENT_1
    b.text_frame.text = text
    return b


def words(s, text, x=0.6, y=3, w=6, h=1):
    tb = s.shapes.add_textbox(I(x), I(y), I(w), I(h))
    tb.text_frame.word_wrap = True
    tb.text_frame.text = text
    return tb


class BrandDeck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.TemporaryDirectory()
        cls.tmp = pathlib.Path(cls.dir.name)
        cls.template = cls.tmp / "t.pptx"
        prs = Presentation()  # python-pptx's own blank template stands in for a company's
        prs.slides.add_slide(prs.slide_layouts[5]).shapes.title.text = "Sample slide to be removed"
        prs.save(cls.template)
        cls.extract(cls.template)
        cls.brand = json.loads((cls.tmp / "brand.json").read_text())

    @classmethod
    def tearDownClass(cls):
        cls.dir.cleanup()

    @classmethod
    def extract(cls, *paths):
        return subprocess.run([sys.executable, "-B", str(HERE.parent / "scripts/extract_brand.py"), str(paths[0]),
                               "--name", "T", "--out", str(cls.tmp / "brand.json"), "--examples",
                               *map(str, paths)], check=True, capture_output=True, text=True).stdout

    def codes(self, *plant, title="Rugby causes four in ten late parcels", mode="present", rules=None):
        """Lint a cover plus one slide per function in plant; return the codes found."""
        prs = BUILD["open_template"](self.template)
        BUILD["title_of"](BUILD["add_slide"](prs, "Title Only")).text = "Rugby needs a second shift"
        for fn in plant:
            s = BUILD["add_slide"](prs, "Title Only")
            BUILD["title_of"](s).text = title
            fn(s)
        prs.save(self.tmp / "d.pptx")
        brand = {**self.brand, "rules": {**self.brand["rules"], **(rules or {})}}
        lint = Lint(self.tmp / "d.pptx", brand, mode)
        lint.run()
        return {f["code"] for f in lint.found}

    def test_clean_deck_is_quiet(self):
        self.assertEqual(self.codes(lambda s: words(s, "Rugby handles a fifth of our volume.")), set())

    def test_each_habit_is_named(self):
        def cards(s, stripe=False, dots=False):
            for i in range(3):
                box(s, 0.5 + 3 * i, 2.5, 2.6, 2, M.ROUNDED_RECTANGLE, "Text")
                if stripe:
                    box(s, 0.5 + 3 * i, 2.5, 0.08, 2)
                if dots:
                    box(s, 0.8 + 3 * i, 2.7, 0.6, 0.6, M.OVAL, "1")

        def styled(attr, value):
            def fn(s):
                run = words(s, "Plain words here").text_frame.paragraphs[0].runs[0]
                if attr == "rgb":
                    run.font.color.rgb = RGBColor.from_string(value)
                else:
                    setattr(run.font, attr, value)
            return fn

        def leads(s):
            tf = words(s, "").text_frame
            for i in range(3):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.add_run().text = "Label: "
                p.runs[0].font.bold = True
                p.add_run().text = "and the rest of it"

        def gradient(s):
            box(s, 1, 3, 2, 1).fill.gradient()

        say = lambda t: (lambda s: words(s, t))  # noqa: E731
        cases = {
            "color": [styled("rgb", "6366F1")],
            "hard-coded-color": [styled("rgb", self.brand["colors"]["accent1"])],
            "font": [styled("name", "Inter")],
            "small-text": [styled("size", Pt(9))],
            "emoji": [say("Launch \U0001F680")],
            "unfinished": [say("Churn was [NEED: Q3 churn]")],
            "stock-words": [say("We leverage our network")],
            "not-x-but-y": [say("It's not just a depot problem, it's a customer problem.")],
            "tail-ing": [say("Late parcels rose, underscoring the problem.")],
            "dashes": [say("Rugby \u2014 our largest \u2014 is late")],
            "no-source": [say("Late parcels rose 41%")],
            "wordy": [say("word " * 60)],
            "bold-lead-bullets": [leads],
            "gradient": [gradient],
            "off-slide": [lambda s: box(s, 9, 3, 3, 1)],
            "card-rows": [cards, cards],
            "accent-stripe": [lambda s: cards(s, stripe=True)],
            "icon-circles": [lambda s: cards(s, dots=True)],
            "title-rule": [lambda s: box(s, 0.5, 1.6, 1.2, 0.05)],
            "takeaway-strips": [lambda s: box(s, 0.5, 6, 9, 0.6, text="So what")] * 3,
            "same-slide": [say("One"), say("Two"), say("Three")],
        }
        for code, plant in cases.items():
            with self.subTest(code):
                self.assertIn(code, self.codes(*plant))

    def test_titles(self):
        body = lambda s: words(s, "Something")  # noqa: E731
        self.assertIn("stock-title", self.codes(body, title="Key Takeaways"))
        self.assertIn("label-title", self.codes(body, title="Depot performance"))
        self.assertIn("no-title", self.codes(body, title=""))
        self.assertIn("empty-ending", self.codes(body, title="Thank You"))

    def test_brand_overrides_the_skill(self):
        fn = lambda s: words(s, "We leverage our network")  # noqa: E731
        self.assertNotIn("stock-words", self.codes(fn, rules={"allow": ["stock-words"]}))
        self.assertNotIn("wordy", self.codes(lambda s: words(s, "word " * 60), mode="read"))

    def test_figure_needs_its_source_once(self):
        first = lambda s: (words(s, "Late parcels rose 41%"), words(s, "Source: depot report", y=6.5))  # noqa: E731
        self.assertNotIn("no-source", self.codes(first, lambda s: words(s, "That 41% is the reason")))

    def test_template_opens_as_potx_without_sample_slides(self):
        potx = self.tmp / "t.potx"
        with zipfile.ZipFile(self.template) as a, zipfile.ZipFile(potx, "w") as b:
            for n in a.namelist():
                b.writestr(n, a.read(n).replace(b"presentationml.presentation.main+xml",
                                                b"presentationml.template.main+xml"))
        prs = BUILD["open_template"](potx)
        self.assertEqual(len(prs.slides), 0)
        BUILD["add_slide"](prs, "Title Only")
        prs.save(self.tmp / "out.pptx")
        names = zipfile.ZipFile(self.tmp / "out.pptx").namelist()
        self.assertEqual(len(names), len(set(names)), "duplicate parts in the saved file")

    def test_extract_warns_on_stock_theme_and_keeps_edits(self):
        path = self.tmp / "brand.json"
        data = json.loads(path.read_text())
        data["rules"]["signature"] = "kept"
        path.write_text(json.dumps(data))
        self.assertIn("stock colors", self.extract(self.template))
        self.assertEqual(json.loads(path.read_text())["rules"]["signature"], "kept")


if __name__ == "__main__":
    unittest.main()
