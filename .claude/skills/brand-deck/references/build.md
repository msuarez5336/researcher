# Building with python-pptx

Needs `pip install python-pptx`. Any tool works if it starts from the company's file and uses its
layouts, but these are the traps in real corporate templates.

```python
import copy, io, zipfile
from pptx import Presentation
from pptx.dml.color import RGBColor  # noqa: only for brands with no theme colors
from pptx.enum.dml import MSO_THEME_COLOR as TC


def open_template(path):
    """Open a .pptx or .potx and remove its sample slides, keeping masters and layouts."""
    raw = io.BytesIO()
    with zipfile.ZipFile(path) as src, zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename == "[Content_Types].xml":  # python-pptx refuses a .potx otherwise
                data = data.replace(b"presentationml.template.main+xml", b"presentationml.presentation.main+xml")
            dst.writestr(item, data)
    raw.seek(0)
    prs = Presentation(raw)
    ids = prs.slides._sldIdLst
    for sld in list(ids):
        prs.part.drop_rel(sld.rId)
        ids.remove(sld)
    for ext in prs.part._element.xpath(".//p:extLst/p:ext[.//*[local-name()='sectionLst']]"):
        ext.getparent().remove(ext)  # sections still pointing at removed slides trigger "repair"
    return prs


def add_slide(prs, layout_name):
    """Add a slide and bring over the page number and footer, which python-pptx leaves behind."""
    layout = next(l for l in prs.slide_layouts if l.name == layout_name)
    slide = prs.slides.add_slide(layout)
    for ph in layout.placeholders:
        if ph.placeholder_format.type in (13, 15):  # slide number, footer
            slide.shapes._spTree.append(copy.deepcopy(ph._element))
    return slide


def title_of(slide):
    """slide.shapes.title is None when a template numbers its title placeholder oddly."""
    return next(p for p in slide.placeholders if p.placeholder_format.type in (1, 3))
```

- Several masters: `prs.slide_layouts` covers only the first. Use `prs.slide_masters[i].slide_layouts`.
- Colors: `font.color.theme_color = TC.ACCENT_1`, `fill.fore_color.theme_color = ...`. Never `RGBColor`
  unless the brand has no theme.
- Fonts: don't set a name. Text then takes the theme font.
- Charts: `placeholder.insert_chart(kind, data)` if the layout has a chart slot, otherwise
  `shapes.add_chart`. Set `has_legend = False`, hide gridlines and color points through the theme.
- Very small chart segments can't hold a label. Remove that label and put a text box beside it.
- Text boxes: set `word_wrap = True`, or they grow sideways from the middle.
- Empty placeholders show "Click to add text" in edit view. Fill or delete each one.
- Replacing text in an existing deck: edit `run.text`. Setting `text_frame.text` wipes the formatting.
- Render to check: `soffice --headless --convert-to pdf deck.pptx`, then `pdftoppm -r 80 -png deck.pdf s`.
  LibreOffice swaps fonts it doesn't have, so line breaks can differ in PowerPoint. Leave slack.
