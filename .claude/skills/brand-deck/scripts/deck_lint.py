#!/usr/bin/env python3
"""Check a deck against the company's brand.json and against the habits that make slides look
machine-made. Reads the .pptx only; it never changes it. Standard library only.

    python3 deck_lint.py deck.pptx --brand brands/acme/brand.json [--mode read] [--json out.json]

FAIL  off-brand, broken or unfinished. Fix every one. Exit code 1 while any remain.
LOOK  a habit that reads as generated. Fix it, or tell the user why it stays.

Codes listed in brand.json rules.allow are skipped: use that when the brand itself does the
thing (a brand with gradient covers allows "gradient"). It cannot see overlap, cropped text or
bad pictures, so render the deck and look at it as well.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ooxml import A, FURNITURE, Package  # noqa: E402

UNFINISHED = re.compile(r"lorem ipsum|\[needs?\b|\bTBD\b|\bTODO\b|\bXX+%?|click to (add|edit)|<[a-z ]+>", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2705\u2728\u274C\u2B50]")
STOCK_TITLES = {
    "agenda", "overview", "introduction", "background", "key takeaways", "takeaways", "conclusion",
    "conclusions", "summary", "executive summary", "next steps", "the challenge", "the solution",
    "our solution", "our approach", "the opportunity", "why it matters", "why now", "deep dive",
    "looking ahead", "the path forward", "thank you", "thanks", "questions", "questions?", "q&a",
    "any questions?", "results", "key insights", "challenges and opportunities", "roadmap",
}
STOCK_WORDS = re.compile(
    r"\b(leverag\w+|unlock\w*|empower\w*|seamless\w*|robust|holistic\w*|synerg\w+|cutting-edge|"
    r"game-chang\w+|best-in-class|world-class|next-gen\w*|state-of-the-art|transformative|"
    r"revolutioni[sz]\w+|supercharg\w+|streamlin\w+|elevat\w+|delv\w+|pivotal|crucial|"
    r"underscor\w+|showcas\w+|landscape|ecosystem|journey|testament|foster\w*|"
    r"actionable insights|drive (?:growth|value|impact|innovation)|future-proof\w*)\b", re.I)
NOT_X_BUT_Y = re.compile(
    r"\bnot (?:just|only|merely|simply)\b.{3,80}?(?:\bbut\b|\bit'?s\b|[.;:\u2014-])|"
    r"\b(?:less|more) about .{3,40}\b(?:more|less) about\b|"
    r"\b(?:isn't|is not|aren't|are not) (?:just )?(?:a|an|the|about)\b.{3,60}[.;,\u2014-]\s*(?:it|they|this)(?:'s|'re| is| are)\b",
    re.I | re.S)
TAIL_ING = re.compile(r", (?:thereby |thus )?(underscoring|highlighting|reflecting|showcasing|enabling|"
                      r"ensuring|driving|empowering|positioning|demonstrating|signal+ing|paving)\b", re.I)
NUMBER = re.compile(r"\d+(?:[.,]\d+)?\s?%|[$\u20ac\u00a3]\s?\d|\b\d+(?:\.\d+)?x\b|\b\d{1,3}(?:,\d{3})+\b")
SOURCE = re.compile(r"\b(source|sources|data|note|based on|per|as of)\b\s*[:,]?", re.I)
CARD_GEOMS = {"rect", "roundRect", "round2SameRect", "snip1Rect"}


def close(a, b, tol=0.06):
    return abs(a - b) <= tol


class Lint:
    def __init__(self, deck, brand, mode):
        self.pkg, self.brand, self.mode = Package(deck), brand, mode
        self.rules = brand.get("rules", {})
        self.allow = set(self.rules.get("allow", []))
        self.found, self.sourced = [], set()
        self.palette = {c.upper().lstrip("#") for c in
                        list(brand["colors"].values()) + brand.get("template_extra_colors", [])
                        + self.rules.get("extra_colors", [])}
        fonts = brand["fonts"]
        self.fonts = {fonts["headings"], fonts["body"], *fonts.get("template_extra", []),
                      *self.rules.get("extra_fonts", [])}

    def add(self, level, code, slide, message):
        if code not in self.allow:
            self.found.append({"level": level, "code": code, "slide": slide, "message": message})

    # ---- one slide ----------------------------------------------------------------------
    def slide(self, n, part):
        pkg = self.pkg
        layout = pkg.layout_of(part)
        master = pkg.master_of(layout)
        shapes = pkg.shapes(part, layout, master)
        content = [s for s in shapes if s.ph_type not in FURNITURE]
        texts = [s for s in content if s.text]
        title = next((s for s in content if s.is_title), None)
        name = pkg.layout_name(layout)
        info = {"n": n, "layout": name, "title": title.text.replace("\n", " ") if title else "",
                "marks": set(), "shape_key": None,
                "cover": n == 1 or bool(title and title.ph_type == "ctrTitle")}
        known = {lay["name"] for lay in self.brand.get("layouts", [])}
        if known and name not in known:
            self.add("FAIL", "layout", n, f'layout "{name}" is not in the company template')

        self.colors_fonts(n, part)
        self.text_checks(n, content, texts, title, layout, info)
        self.shape_checks(n, content, texts, title, info)

        kinds = collections.Counter()
        for s in content:
            if s.is_title:
                continue
            kinds[s.kind if s.kind != "sp" else "text" if s.text else "shape"] += 1
        info["shape_key"] = (name, tuple(sorted(kinds.items())))
        info["content"] = not info["cover"] and len(kinds) > 0
        return info

    def colors_fonts(self, n, part):
        parts = [part] + self.pkg.related(part, "chart")
        bad_c, bad_f, fixed = collections.Counter(), collections.Counter(), 0
        for p in parts:
            root = self.pkg.xml(p)
            for c in root.iter(A + "srgbClr"):
                val = c.get("val", "").upper()
                if val not in self.palette:
                    bad_c[val] += 1
                else:
                    fixed += 1
            for tag in ("latin", "ea", "cs"):
                for f in root.iter(A + tag):
                    face = f.get("typeface", "")
                    if tag == "latin" and face and not face.startswith("+") and face not in self.fonts:
                        bad_f[face] += 1
        if bad_c:
            self.add("FAIL", "color", n, "colors not in the brand: " +
                     ", ".join(f"{c} (x{k})" for c, k in bad_c.most_common(6)))
        if bad_f:
            self.add("FAIL", "font", n, "fonts not in the brand: " + ", ".join(bad_f))
        if fixed:
            self.add("LOOK", "hard-coded-color", n,
                     f"{fixed} brand color(s) typed as hex; use the theme color so a rebrand carries through")
        fills = self.pkg.xml(part).iter(A + "gradFill")
        if any(True for _ in fills):
            self.add("LOOK", "gradient", n, "gradient fill added on the slide")
        effects = [e for e in self.pkg.xml(part).iter(A + "effectLst") if len(e)]
        if effects:
            self.add("LOOK", "effects", n, f"{len(effects)} shadow/glow effect(s) added on the slide")

    def text_checks(self, n, content, texts, title, layout, info):
        rules, everything = self.rules, "\n".join(s.text for s in texts)
        flat = everything.replace("\u2019", "'")
        has_title_slot = any(self.pkg._ph(e) and self.pkg._ph(e)[0] in ("title", "ctrTitle")
                             for e in self.pkg.xml(layout).iter() if e.tag.endswith("}sp"))
        if title is None or not title.text:
            if has_title_slot:
                self.add("FAIL", "no-title", n, "the title placeholder is empty or missing "
                         "(screen readers and the outline view need it)")
        for s in content:
            if s.ph and s.kind == "sp" and not s.text and not s.is_title:
                self.add("FAIL", "empty-placeholder", n, f'"{s.name}" is empty; fill it or delete it')
        hit = UNFINISHED.search(everything)
        if hit:
            self.add("FAIL", "unfinished", n, f'unfinished text: "{hit.group(0)}"')
        if EMOJI.search(everything):
            self.add("FAIL", "emoji", n, f'emoji in slide text: {EMOJI.search(everything).group(0)}')
        for term in self.brand.get("voice", {}).get("never_say", []):
            if re.search(r"\b" + re.escape(term) + r"\b", flat, re.I):
                self.add("FAIL", "never-say", n, f'the brand never says "{term}"')

        floor = rules.get("min_text_pt", 11)
        small = [(p["size"], p["text"]) for s in texts for p in s.paras
                 if p["text"] and p["size"] < floor and not SOURCE.match(p["text"])]
        if small:
            self.add("FAIL", "small-text", n, f'{min(small)[0]:g} pt text (floor {floor}): "{min(small)[1][:50]}"')
        tiny = [p for s in texts for p in s.paras if p["text"] and p["size"] < 8]
        if tiny and not small:
            self.add("FAIL", "small-text", n, f'{tiny[0]["size"]:g} pt source line; keep sources at 8 pt or more')

        limit = rules.get("max_words", {}).get(self.mode, 50)
        words = sum(len(p["text"].split()) for s in texts if s.kind != "table" for p in s.paras
                    if not SOURCE.match(p["text"]))
        if words > limit:
            self.add("LOOK", "wordy", n, f"{words} words (limit for a deck people {self.mode} is {limit}); "
                     "split the slide or move detail to the notes")

        stock = sorted({m.group(0).lower() for m in STOCK_WORDS.finditer(flat)})
        if stock:
            self.add("LOOK", "stock-words", n, "stock words: " + ", ".join(stock))
        m = NOT_X_BUT_Y.search(flat)
        if m:
            self.add("LOOK", "not-x-but-y", n, f'"{" ".join(m.group(0).split())[:80]}"')
        m = TAIL_ING.search(flat)
        if m:
            self.add("LOOK", "tail-ing", n, f'sentence trails off into "{m.group(1)}..."; state the effect or stop')
        if everything.count("\u2014") + everything.count(" -- ") >= 2:
            self.add("LOOK", "dashes", n, f"{everything.count(chr(0x2014))} em dashes on one slide")
        leads = sum(p["bold_lead"] for s in texts if not s.is_title for p in s.paras)
        if leads >= 3:
            self.add("LOOK", "bold-lead-bullets", n, f'{leads} bullets built as "bold label + explanation"')
        for s in texts:
            for p in s.paras:
                if p["align"] == "ctr" and len(p["text"].split()) > 12:
                    self.add("LOOK", "centered-text", n, f'centered running text: "{p["text"][:50]}"')
                    break
        # A figure needs a source where it first appears; repeating it later is fine.
        figures = {re.sub(r"\s", "", m.group(0)) for m in NUMBER.finditer(everything)}
        if any(SOURCE.match(p["text"]) for s in texts for p in s.paras):
            self.sourced |= figures
        elif not info["cover"] and (figures - self.sourced or any(s.kind == "chart" for s in content)):
            new = ", ".join(sorted(figures - self.sourced)[:4]) or "a chart"
            self.add("LOOK", "no-source", n, f"no source line for {new}")

        if title and title.text and not info["cover"]:
            bare = info["title"].strip().rstrip(".:!").lower()
            if bare in STOCK_TITLES or info["title"].strip().lower() in STOCK_TITLES:
                self.add("LOOK", "stock-title", n, f'"{info["title"]}" could head any deck; say what the slide shows')
            elif len(bare.split()) <= 3 and len(content) > 1:
                self.add("LOOK", "label-title", n, f'"{info["title"]}" names a topic; state the point instead')
            box = title.box
            if box:
                for s in texts:
                    if s is title or not s.box or s.ph:
                        continue
                    above = s.box[1] < box[1] + 0.05 and s.box[1] + s.box[3] <= box[1] + box[3] * 0.4
                    if above and len(s.text.split()) <= 5 and close(s.box[0], box[0], 0.3):
                        info["marks"].add("eyebrow")

    def shape_checks(self, n, content, texts, title, info):
        W, H = self.pkg.width, self.pkg.height
        for s in content:
            if not s.box or s.kind == "pic":
                continue
            x, y, w, h = s.box
            if x < -0.02 or y < -0.02 or x + w > W + 0.02 or y + h > H + 0.02:
                self.add("FAIL", "off-slide", n, f'"{s.name}" runs past the slide edge')

        # Rows of identical boxes.
        cards = [s for s in content if s.kind == "sp" and not s.ph and s.geom in CARD_GEOMS and s.box
                 and s.box[2] > 1 and s.box[3] > 0.8 and (s.filled() or s.text)]
        rows = []
        for s in cards:
            for row in rows:
                r = row[0].box
                if close(r[1], s.box[1]) and close(r[2], s.box[2]) and close(r[3], s.box[3]):
                    row.append(s)
                    break
            else:
                rows.append([s])
        biggest = max((len(r) for r in rows), default=0)
        if biggest >= 3:
            info["marks"].add("card-row")
            info["cards"] = biggest

        ovals = [s for s in content if s.geom == "ellipse" and s.box and s.box[2] < 1.2
                 and close(s.box[2], s.box[3], 0.05) and s.filled()]
        sizes = collections.Counter(round(s.box[2], 1) for s in ovals)
        if sizes and max(sizes.values()) >= 3:
            self.add("LOOK", "icon-circles", n, f"{max(sizes.values())} matching circles holding icons or numbers")

        stripes = 0
        for s in content:
            if s.kind == "sp" and s.box and s.box[2] <= 0.14 and s.box[3] >= 0.5 and s.filled():
                if any(c is not s and close(c.box[0], s.box[0], 0.15) and close(c.box[3], s.box[3], 0.2)
                       and close(c.box[1], s.box[1], 0.15) for c in cards):
                    stripes += 1
        if stripes:
            self.add("LOOK", "accent-stripe", n, f"{stripes} box(es) with a colored stripe down one edge")

        if title and title.box:
            tx, ty, tw, th = title.box
            for s in content:
                if s.kind in ("sp", "cxnSp") and not s.ph and s.box and s.box[3] <= 0.08 and s.box[2] >= 0.4 \
                        and ty + th * 0.4 <= s.box[1] <= ty + th + 0.35 and close(s.box[0], tx, 0.4):
                    self.add("LOOK", "title-rule", n, "decorative line under the title")
                    break
        for s in texts:
            if not s.ph and s.box and s.filled() and s.box[2] > W * 0.75 and s.box[1] > H * 0.72 and s.box[3] < 1.3:
                info["marks"].add("bottom-strip")
        listed = [s for s in texts if not s.is_title and s.kind == "sp" and len(s.paras) >= 2]
        for s in listed:
            info.setdefault("lists", []).append(sum(1 for p in s.paras if p["text"]))
        if info.get("cards"):
            info.setdefault("lists", []).append(info["cards"])

    # ---- the whole deck -----------------------------------------------------------------
    def run(self):
        slides = [self.slide(i, p) for i, p in enumerate(self.pkg.slides(), 1)]
        body = [s for s in slides if s["content"]]
        if not slides:
            self.add("FAIL", "empty-deck", None, "the deck has no slides")
            return slides

        def share(mark):
            return [s["n"] for s in slides if mark in s["marks"]]

        cards = share("card-row")
        if len(cards) > max(1, len(body) // 6):
            self.add("LOOK", "card-rows", None, f"rows of identical boxes on slides {cards}")
        for mark, code, text in (("eyebrow", "eyebrows", "small label above the title"),
                                 ("bottom-strip", "takeaway-strips", "takeaway strip along the bottom")):
            hit = share(mark)
            if len(hit) >= 3 and len(hit) > len(body) * 0.4:
                self.add("LOOK", code, None, f"{text} repeated on slides {hit}")
        run = 1
        for a, b in zip(slides, slides[1:]):
            run = run + 1 if a["shape_key"] == b["shape_key"] and b["content"] else 1
            if run == 3:
                self.add("LOOK", "same-slide", b["n"], f"slides {b['n'] - 2}-{b['n']} are built identically")
        lists = [k for s in slides for k in s.get("lists", [])]
        if len(lists) >= 4 and lists.count(3) / len(lists) >= 0.7:
            self.add("LOOK", "threes", None, f"{lists.count(3)} of {len(lists)} lists and card rows have exactly three items")
        last = slides[-1]["title"].strip().rstrip("!.").lower()
        if last in {"thank you", "thanks", "questions?", "questions", "q&a", "any questions?"}:
            self.add("LOOK", "empty-ending", slides[-1]["n"], "ends on a thank-you slide; end on the decision or the next step")
        seen = collections.defaultdict(list)
        for s in body:
            if s["title"]:
                seen[s["title"].lower()].append(s["n"])
        for t, ns in seen.items():
            if len(ns) > 1:
                self.add("LOOK", "repeated-title", None, f'slides {ns} share the title "{t}"')
        return slides


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deck")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--mode", choices=("present", "read"), default="present",
                    help="present = shown by a speaker; read = sent and read alone")
    ap.add_argument("--json", type=pathlib.Path, help="also write the findings here")
    ap.add_argument("--titles", action="store_true", help="print only the slide titles, in order")
    args = ap.parse_args()
    lint = Lint(args.deck, json.loads(pathlib.Path(args.brand).read_text(encoding="utf-8")), args.mode)
    slides = lint.run()
    if args.titles:
        for s in slides:
            print(f"{s['n']:>3}  {s['title'] or '(no title)'}")
        return 0
    order = sorted(lint.found, key=lambda f: (f["level"] != "FAIL", f["slide"] or 0))
    for f in order:
        where = f"slide {f['slide']}" if f["slide"] else "deck"
        print(f"{f['level']}  {where:<9} {f['code']:<18} {f['message']}")
    fails = sum(f["level"] == "FAIL" for f in order)
    print(f"{len(slides)} slides: {fails} FAIL, {len(order) - fails} LOOK")
    if args.json:
        args.json.write_text(json.dumps({"passed": fails == 0, "findings": order}, indent=2,
                                        ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
