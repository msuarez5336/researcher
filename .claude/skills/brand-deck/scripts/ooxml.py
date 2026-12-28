"""Read-only helpers for .pptx/.potx files. Standard library only.

Shared by extract_brand.py and deck_lint.py. Sizes and positions come back in inches,
font sizes in points. Placeholder position and text size are resolved through the
slide -> layout -> master chain, the way PowerPoint does it.
"""
import posixpath
import zipfile
import xml.etree.ElementTree as ET

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
EMU = 914400
THEME_SLOTS = ("dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
               "accent4", "accent5", "accent6", "hlink", "folHlink")
FURNITURE = {"dt", "ftr", "sldNum", "hdr"}


class Shape:
    """One drawn object, with group offsets already applied."""

    def __init__(self, el, kind, box, ph):
        self.el, self.kind, self.box, self.ph = el, kind, box, ph
        nv = el.find(".//" + P + "cNvPr")
        self.name = nv.get("name", "") if nv is not None else ""
        geom = el.find(P + "spPr/" + A + "prstGeom")
        self.geom = geom.get("prst") if geom is not None else None
        self.paras = []  # filled by Package.shapes: dicts with text, level, size, align, bold_lead

    @property
    def ph_type(self):
        return self.ph[0] if self.ph else None

    @property
    def is_title(self):
        return self.ph_type in ("title", "ctrTitle")

    @property
    def text(self):
        return "\n".join(p["text"] for p in self.paras if p["text"].strip())

    @property
    def sp_pr(self):
        return self.el.find(P + "spPr")

    def filled(self):
        pr = self.sp_pr
        if pr is None:
            return False
        if any(pr.find(A + t) is not None for t in ("solidFill", "gradFill", "blipFill", "pattFill")):
            return True
        return False


class Package:
    def __init__(self, path):
        self.path = str(path)
        self.zip = zipfile.ZipFile(path)
        self.names = set(self.zip.namelist())
        self._xml, self._rels = {}, {}
        self.pres = "ppt/presentation.xml"
        root = self.xml(self.pres)
        size = root.find(P + "sldSz")
        self.width = int(size.get("cx")) / EMU
        self.height = int(size.get("cy")) / EMU

    def xml(self, part):
        if part not in self._xml:
            self._xml[part] = ET.fromstring(self.zip.read(part))
        return self._xml[part]

    def rels(self, part):
        """{rId: (short type, target part)} for internal relationships."""
        if part not in self._rels:
            folder, name = posixpath.split(part)
            rel_part = f"{folder}/_rels/{name}.rels"
            out = {}
            if rel_part in self.names:
                for rel in self.xml(rel_part):
                    if rel.get("TargetMode") == "External":
                        continue
                    target = rel.get("Target")
                    target = target.lstrip("/") if target.startswith("/") else \
                        posixpath.normpath(posixpath.join(folder, target))
                    out[rel.get("Id")] = (rel.get("Type").rsplit("/", 1)[-1], target)
            self._rels[part] = out
        return self._rels[part]

    def related(self, part, kind):
        return [t for k, t in self.rels(part).values() if k == kind and t in self.names]

    def slides(self):
        rels = self.rels(self.pres)
        ids = self.xml(self.pres).findall(f"{P}sldIdLst/{P}sldId")
        return [rels[i.get(R + "id")][1] for i in ids if i.get(R + "id") in rels]

    def masters(self):
        return self.related(self.pres, "slideMaster")

    def layouts(self, master):
        rels = self.rels(master)
        ids = self.xml(master).findall(f"{P}sldLayoutIdLst/{P}sldLayoutId")
        return [rels[i.get(R + "id")][1] for i in ids if i.get(R + "id") in rels]

    def layout_of(self, slide):
        found = self.related(slide, "slideLayout")
        return found[0] if found else None

    def master_of(self, layout):
        found = self.related(layout, "slideMaster") if layout else []
        return found[0] if found else None

    def layout_name(self, layout):
        c = self.xml(layout).find(P + "cSld") if layout else None
        return c.get("name", "") if c is not None else ""

    def theme(self, master=None):
        """(colors by slot, major font, minor font)."""
        master = master or self.masters()[0]
        root = self.xml(self.related(master, "theme")[0])
        colors = {}
        scheme = root.find(f"{A}themeElements/{A}clrScheme")
        for slot in THEME_SLOTS:
            el = scheme.find(A + slot)
            if el is not None and len(el):
                colors[slot] = (el[0].get("lastClr") or el[0].get("val") or "").upper()
        fonts = root.find(f"{A}themeElements/{A}fontScheme")
        major = fonts.find(f"{A}majorFont/{A}latin").get("typeface")
        minor = fonts.find(f"{A}minorFont/{A}latin").get("typeface")
        return colors, major, minor

    # ---- shapes -------------------------------------------------------------------------
    @staticmethod
    def _ph(el):
        ph = el.find(f".//{P}nvPr/{P}ph")
        return (ph.get("type", "body"), ph.get("idx", "0")) if ph is not None else None

    @staticmethod
    def _xfrm(el):
        x = el.find(f"{P}spPr/{A}xfrm")
        if x is None:
            x = el.find(P + "xfrm")
        if x is None or x.find(A + "off") is None or x.find(A + "ext") is None:
            return None
        off, ext = x.find(A + "off"), x.find(A + "ext")
        return tuple(int(v) for v in (off.get("x"), off.get("y"), ext.get("cx"), ext.get("cy")))

    def _parent_ph(self, part, ph):
        """Matching placeholder element on a layout (by idx, then type) or master (by type)."""
        if part is None or ph is None:
            return None
        alias = {"ctrTitle": "title", "subTitle": "body", "obj": "body"}
        kind = alias.get(ph[0], ph[0])
        same_type = None
        for el in self.xml(part).iter(P + "sp"):
            cand = self._ph(el)
            if not cand:
                continue
            ck = alias.get(cand[0], cand[0])
            if cand[1] == ph[1] and ph[1] != "0":
                return el
            if ck == kind and same_type is None:
                same_type = el
        return same_type

    def shapes(self, part, layout=None, master=None):
        """Flat list of shapes in z-order. Pass layout and master to resolve inheritance."""
        tree = self.xml(part).find(f"{P}cSld/{P}spTree")
        out = []

        def walk(node, sx, sy, ox, oy):
            for el in node:
                tag = el.tag.replace(P, "")
                if tag == "grpSp":
                    g = el.find(f"{P}grpSpPr/{A}xfrm")
                    nsx, nsy, nox, noy = sx, sy, ox, oy
                    if g is not None and g.find(A + "chOff") is not None:
                        off, ext = g.find(A + "off"), g.find(A + "ext")
                        co, ce = g.find(A + "chOff"), g.find(A + "chExt")
                        kx = int(ext.get("cx")) / max(int(ce.get("cx")), 1)
                        ky = int(ext.get("cy")) / max(int(ce.get("cy")), 1)
                        nox = ox + sx * (int(off.get("x")) - kx * int(co.get("x")))
                        noy = oy + sy * (int(off.get("y")) - ky * int(co.get("y")))
                        nsx, nsy = sx * kx, sy * ky
                    walk(el, nsx, nsy, nox, noy)
                    continue
                if tag not in ("sp", "pic", "graphicFrame", "cxnSp"):
                    continue
                ph = self._ph(el)
                lay_el = self._parent_ph(layout, ph)
                mas_el = self._parent_ph(master, ph)
                xf = self._xfrm(el)
                if xf is None:
                    for parent in (lay_el, mas_el):
                        if parent is not None and self._xfrm(parent):
                            xf = self._xfrm(parent)
                            break
                box = None
                if xf:
                    box = ((ox + sx * xf[0]) / EMU, (oy + sy * xf[1]) / EMU,
                           sx * xf[2] / EMU, sy * xf[3] / EMU)
                kind = tag
                if tag == "graphicFrame":
                    kind = "table" if el.find(f".//{A}tbl") is not None else \
                        "chart" if "chart" in (el.find(f".//{A}graphicData").get("uri") or "") else "graphic"
                shape = Shape(el, kind, box, ph)
                shape.paras = self._paras(el, ph, lay_el, mas_el, master)
                out.append(shape)

        walk(tree, 1, 1, 0, 0)
        return out

    def _paras(self, el, ph, lay_el, mas_el, master):
        out = []
        body = el.find(P + "txBody")
        scale = 1.0
        if body is not None:
            fit = body.find(f"{A}bodyPr/{A}normAutofit")
            if fit is not None and fit.get("fontScale"):
                scale = int(fit.get("fontScale").rstrip("%")) / 100000
        for para in el.iter(A + "p"):
            ppr = para.find(A + "pPr")
            level = int(ppr.get("lvl", 0)) if ppr is not None else 0
            runs = [r for r in para if r.tag in (A + "r", A + "fld")]
            text = "".join((t.text or "") for r in para for t in
                           (r.findall(A + "t") if r.tag != A + "br" else [])).strip()
            sizes, first_bold = [], False
            for i, run in enumerate(runs):
                rpr = run.find(A + "rPr")
                t = run.findtext(A + "t") or ""
                if i == 0 and rpr is not None and rpr.get("b") in ("1", "true"):
                    first_bold = True
                if t.strip():
                    sz = rpr.get("sz") if rpr is not None else None
                    sizes.append(int(sz) / 100 if sz else None)
            inherited = self._inherited_size(level, ph, body, lay_el, mas_el, master)
            size = min((s or inherited for s in sizes), default=inherited) * scale
            lead = (runs[0].findtext(A + "t") or "").strip() if runs else ""
            out.append({
                "text": text, "level": level, "size": round(size, 1),
                "align": ppr.get("algn") if ppr is not None else None,
                "bold_lead": first_bold and len(runs) > 1 and 0 < len(lead) < len(text),
            })
        return out

    def _inherited_size(self, level, ph, body, lay_el, mas_el, master):
        tag = f"{A}lvl{level + 1}pPr/{A}defRPr"
        chain = [body.find(A + "lstStyle") if body is not None else None]
        chain += [e.find(f"{P}txBody/{A}lstStyle") for e in (lay_el, mas_el) if e is not None]
        if master and ph:
            style = "titleStyle" if ph[0] in ("title", "ctrTitle") else \
                "otherStyle" if ph[0] in FURNITURE else "bodyStyle"
            chain.append(self.xml(master).find(f"{P}txStyles/{P}{style}"))
        else:
            chain.append(self.xml(self.pres).find(P + "defaultTextStyle"))
        for node in chain:
            rpr = node.find(tag) if node is not None else None
            if rpr is not None and rpr.get("sz"):
                return int(rpr.get("sz")) / 100
        return 18.0
