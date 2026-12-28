#!/usr/bin/env python3
"""Read a company's PowerPoint template into brand.json, the file deck_lint.py checks against.

    python3 extract_brand.py template.potx --name "Acme" --out brands/acme/brand.json
    python3 extract_brand.py template.potx --name "Acme" --out brands/acme/brand.json \
        --examples q3-board.pptx sales-kickoff.pptx

The template gives the palette, fonts and layouts. --examples are decks people at the company
made and like: they give the house style (title length, words per slide, slide types).
Re-running keeps the "rules" and "voice" blocks a person has edited. Standard library only.
"""
import argparse
import collections
import json
import pathlib
import statistics
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ooxml import A, FURNITURE, Package  # noqa: E402

# Accent 1 of the themes PowerPoint ships with. Seeing one means nobody set up a brand theme.
OFFICE_ACCENT1 = {"4F81BD", "5B9BD5", "4472C4", "156082"}

DEFAULT_RULES = {
    "min_text_pt": 11,
    "max_words": {"present": 50, "read": 160},
    "extra_colors": [],
    "extra_fonts": [],
    "allow": [],
    "logo": "Comes from the layouts. Never place, recolour or redraw it on a slide.",
    "accent_use": "",
    "signature": "",
}
DEFAULT_VOICE = {"sounds_like": "", "sample_lines": [], "never_say": [], "house_terms": {}}


def hard_coded(pkg, part):
    """Hex colors and font names written directly on a part instead of taken from the theme."""
    root = pkg.xml(part)
    colors = [c.get("val", "").upper() for c in root.iter(A + "srgbClr")]
    fonts = [f.get("typeface", "") for f in root.iter(A + "latin")]
    return colors, [f for f in fonts if f and not f.startswith("+")]


def read_layouts(pkg):
    layouts, pictures = [], []
    for master in pkg.masters():
        for part in pkg.layouts(master):
            slots = []
            for s in pkg.shapes(part, None, master):
                if s.kind == "pic" and s.ph is None:
                    pictures.append(s.name)
                if not s.ph or s.ph_type in FURNITURE:
                    continue
                size = pkg._inherited_size(0, s.ph, None, s.el, pkg._parent_ph(master, s.ph), master)
                slots.append({"type": s.ph_type, "idx": int(s.ph[1]), "name": s.name,
                              "text_pt": size,
                              "box_in": [round(v, 2) for v in s.box] if s.box else None})
            layouts.append({"name": pkg.layout_name(part), "placeholders": slots})
    return layouts


def house_style(paths):
    """What people at the company actually do, measured from decks they made."""
    title_words, words, layouts, sizes, slides = [], [], collections.Counter(), [], 0
    titles = []
    for path in paths:
        pkg = Package(path)
        for slide in pkg.slides():
            slides += 1
            layout = pkg.layout_of(slide)
            layouts[pkg.layout_name(layout)] += 1
            count = 0
            for s in pkg.shapes(slide, layout, pkg.master_of(layout)):
                if s.ph_type in FURNITURE:
                    continue
                count += len(s.text.split())
                if s.is_title and s.text:
                    title_words.append(len(s.text.split()))
                    titles.append(" ".join(s.text.split()))
                elif s.kind == "sp":
                    sizes += [p["size"] for p in s.paras if p["text"]]
            words.append(count)
    if not slides:
        return None
    return {
        "from": [pathlib.Path(p).name for p in paths],
        "slides": slides,
        "median_title_words": statistics.median(title_words) if title_words else None,
        "median_words_per_slide": statistics.median(words),
        "most_words_on_a_slide": max(words),
        "smallest_text_pt": min(sizes) if sizes else None,
        "layouts_used": dict(layouts.most_common()),
        "sample_titles": titles[:12],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("template", help=".pptx or .potx")
    ap.add_argument("--name", required=True)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--examples", nargs="*", default=[], help="decks made by people at the company")
    args = ap.parse_args()

    pkg = Package(args.template)
    colors, major, minor = pkg.theme()
    old = json.loads(args.out.read_text(encoding="utf-8")) if args.out.exists() else {}

    # Colors and fonts the template itself writes outside its theme are part of the brand too.
    extra_c, extra_f = collections.Counter(), collections.Counter()
    for master in pkg.masters():
        for part in [master] + pkg.layouts(master):
            c, f = hard_coded(pkg, part)
            extra_c.update(c)
            extra_f.update(f)
    used_c, used_f = collections.Counter(), collections.Counter()
    for path in [args.template, *args.examples]:
        deck = Package(path)
        for slide in deck.slides():
            c, f = hard_coded(deck, slide)
            used_c.update(c)
            used_f.update(f)
    outside_c = [(c, k) for c, k in used_c.most_common() if c not in colors.values() and c not in extra_c]
    outside_f = [(f, k) for f, k in used_f.most_common() if f not in (major, minor) and f not in extra_f]
    brand = {
        "name": args.name,
        "template": pathlib.Path(args.template).name,
        "slide_in": [round(pkg.width, 3), round(pkg.height, 3)],
        "colors": colors,
        "template_extra_colors": sorted(set(extra_c) - set(colors.values())),
        "fonts": {"headings": major, "body": minor,
                  "template_extra": sorted(set(extra_f) - {major, minor})},
        "layouts": read_layouts(pkg),
        "house_style": house_style(args.examples) if args.examples else old.get("house_style"),
        "voice": {**DEFAULT_VOICE, **old.get("voice", {})},
        "rules": {**DEFAULT_RULES, **old.get("rules", {})},
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(brand, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"{args.out}: {args.name}, {brand['slide_in'][0]} x {brand['slide_in'][1]} in")
    print("  colors  " + "  ".join(f"{k}={v}" for k, v in colors.items()))
    print(f"  fonts   headings={major}  body={minor}")
    for lay in brand["layouts"]:
        print(f"  layout  {lay['name']}: " + (", ".join(p["type"] for p in lay["placeholders"]) or "no placeholders"))
    if brand["house_style"]:
        h = brand["house_style"]
        print(f"  house   {h['slides']} slides, titles ~{h['median_title_words']} words, "
              f"~{h['median_words_per_slide']} words a slide, smallest text {h['smallest_text_pt']} pt")
    if colors.get("accent1") in OFFICE_ACCENT1:
        print("  WARNING this theme still has PowerPoint's stock colors, so it is probably not the real "
              "brand.\n          Ask for the official template, or put the brand colors and fonts in "
              "\"colors\" and \"fonts\" by hand.")
    if outside_c or outside_f:
        print("  typed directly on slides, outside the theme (ask whether these are brand; if so add them "
              "to rules.extra_colors / extra_fonts):")
        print("          " + "  ".join(f"{v} x{k}" for v, k in outside_c[:8] + outside_f[:4]))
    blank = [k for k in ("accent_use", "signature") if not brand["rules"][k]]
    blank += [k for k in ("sounds_like", "sample_lines") if not brand["voice"][k]]
    if blank:
        print("  still blank, a person has to fill these in: " + ", ".join(blank))


if __name__ == "__main__":
    main()
