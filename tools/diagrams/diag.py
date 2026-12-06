"""Tiny diagram model that exports both draw.io XML and an SVG preview."""
import html
import math
import xml.etree.ElementTree as ET

PRO = True
STYLES = {
    # kind: (fill, stroke, font colour)
    "ext": ("#E2E8F0", "#334155", "#0F172A"),
    "proc": ("#DBEAFE", "#2563EB", "#0F172A"),
    "store": ("#F3E8FF", "#9333EA", "#0F172A"),
    "edge_svc": ("#DBEAFE", "#2563EB", "#0F172A"),
    "id_svc": ("#FFEDD5", "#EA580C", "#0F172A"),
    "app_svc": ("#DCFCE7", "#16A34A", "#0F172A"),
    "data_svc": ("#F3E8FF", "#9333EA", "#0F172A"),
    "ai_svc": ("#FEF3C7", "#D97706", "#0F172A"),
    "plat_svc": ("#F1F5F9", "#475569", "#0F172A"),
    "sec_svc": ("#FEE2E2", "#DC2626", "#0F172A"),
    "note": ("#FEF9C3", "#CA8A04", "#0F172A"),
}
PRO_NODE = ("#F1F5F9", "#334155", "#0F172A")
PRO_STORE = ("#FFFFFF", "#334155", "#0F172A")
PRO_NOTE = ("#FFFFFF", "#94A3B8", "#0F172A")
BOUNDARY_WORDS = ("TB-", "Per-client", "AI zone", "Staff path", "Staff cross-client")
ZONE_COLOURS = {"grey": "#64748B", "blue": "#2563EB", "green": "#16A34A",
                "red": "#DC2626", "orange": "#EA580C", "purple": "#9333EA"}


class Diagram:
    def __init__(self, name, width, height):
        self.name, self.w, self.h = name, width, height
        self.items, self.edges = [], []
        self._n = 10

    def _id(self):
        self._n += 1
        return f"c{self._n}"

    def text(self, label, x, y, w, h, size=12, bold=False, align="left"):
        i = self._id()
        self.items.append(dict(id=i, kind="text", label=label, x=x, y=y, w=w, h=h,
                               size=size, bold=bold, align=align))
        return i

    def zone(self, label, x, y, w, h, colour="grey"):
        i = self._id()
        self.items.append(dict(id=i, kind="zone", label=label, x=x, y=y, w=w, h=h,
                               colour=ZONE_COLOURS[colour]))
        return i

    def node(self, label, x, y, w, h, kind="proc", size=11):
        i = self._id()
        self.items.append(dict(id=i, kind=kind, label=label, x=x, y=y, w=w, h=h, size=size))
        return i

    def edge(self, src, tgt, label="", dashed=False, both=False, pos=0.5):
        self.edges.append(dict(id=self._id(), src=src, tgt=tgt, label=label,
                               dashed=dashed, both=both, pos=pos))

    # ---------- draw.io ----------
    def _drawio_style(self, it):
        k = it["kind"]
        if k == "text":
            return (f"text;html=1;whiteSpace=wrap;fontSize={it['size']};"
                    f"fontStyle={1 if it['bold'] else 0};align={it['align']};verticalAlign=top;")
        if k == "zone":
            c = it["colour"]
            if PRO:
                b = any(w in it["label"] for w in BOUNDARY_WORDS)
                c = "#DC2626" if b else "#64748B"
                dash = "dashed=1;dashPattern=8 4;" if b else "dashed=0;"
                return (f"rounded=1;arcSize=2;{dash}fillColor=none;strokeColor={c};strokeWidth={2 if b else 1};"
                        f"verticalAlign=top;align=left;spacingLeft=8;spacingTop=2;fontStyle=1;fontSize=12;"
                        f"fontColor={'#B91C1C' if b else '#334155'};html=1;whiteSpace=wrap;")
            return (f"rounded=1;arcSize=2;dashed=1;dashPattern=8 4;fillColor=none;strokeColor={c};"
                    f"strokeWidth=2;verticalAlign=top;align=left;spacingLeft=8;spacingTop=2;"
                    f"fontStyle=1;fontSize=12;fontColor={c};html=1;whiteSpace=wrap;")
        f, s, fc = self._pal(k)
        base = f"html=1;whiteSpace=wrap;fillColor={f};strokeColor={s};fontColor={fc};fontSize={it['size']};"
        if k == "proc":
            return "ellipse;" + base
        if k == "store":
            return "shape=partialRectangle;left=0;right=0;top=1;bottom=1;strokeWidth=2;" + base
        if k == "note":
            return "shape=note;size=14;align=left;spacingLeft=6;verticalAlign=top;" + base
        return "rounded=1;arcSize=10;" + base

    @staticmethod
    def _pal(k):
        if not PRO:
            return STYLES[k]
        return PRO_STORE if k == "store" else PRO_NOTE if k == "note" else PRO_NODE

    def to_drawio(self, path, page_name):
        mx = ET.Element("mxfile", host="app.diagrams.net")
        d = ET.SubElement(mx, "diagram", id=self.name, name=page_name)
        m = ET.SubElement(d, "mxGraphModel", grid="1", gridSize="10", guides="1", tooltips="1",
                          connect="1", arrows="1", fold="1", page="1", pageScale="1",
                          pageWidth=str(self.w), pageHeight=str(self.h), math="0", shadow="0")
        r = ET.SubElement(m, "root")
        ET.SubElement(r, "mxCell", id="0")
        ET.SubElement(r, "mxCell", id="1", parent="0")
        for it in self.items:
            c = ET.SubElement(r, "mxCell", id=it["id"], value=it["label"],
                              style=self._drawio_style(it), vertex="1", parent="1")
            ET.SubElement(c, "mxGeometry", x=str(it["x"]), y=str(it["y"]), width=str(it["w"]),
                          height=str(it["h"]), **{"as": "geometry"})
        for e in self.edges:
            st = ("html=1;rounded=0;endArrow=block;strokeColor=#475569;fontSize=10;"
                  "labelBackgroundColor=#FFFFFF;fontColor=#0F172A;")
            if e["dashed"]:
                st += "dashed=1;"
            if e["both"]:
                st += "startArrow=block;"
            c = ET.SubElement(r, "mxCell", id=e["id"], value=e["label"], style=st, edge="1",
                              parent="1", source=e["src"], target=e["tgt"])
            g = ET.SubElement(c, "mxGeometry", relative="1", **{"as": "geometry"})
            if e["pos"] != 0.5:
                g.set("x", str(round(e["pos"] * 2 - 1, 2)))
        ET.ElementTree(mx).write(path, encoding="utf-8", xml_declaration=True)

    # ---------- SVG preview ----------
    @staticmethod
    def _lines(label):
        txt = label.replace("<br/>", "\n").replace("<br>", "\n")
        out = []
        for ln in txt.split("\n"):
            bold = "<b>" in ln
            for t in ("<b>", "</b>", "<i>", "</i>"):
                ln = ln.replace(t, "")
            out.append((html.unescape(ln), bold))
        return out

    def _text_svg(self, it, cx=None, top=None, anchor="middle", colour="#0F172A"):
        lines = self._lines(it["label"])
        size = it.get("size", 11)
        lh = size * 1.25
        if top is None:
            top = it["y"] + it["h"] / 2 - lh * len(lines) / 2 + size * 0.9
        if cx is None:
            cx = it["x"] + it["w"] / 2
        parts = []
        for k, (t, b) in enumerate(lines):
            parts.append(f'<text x="{cx}" y="{top + k * lh:.1f}" font-size="{size}" '
                         f'text-anchor="{anchor}" font-weight="{"bold" if b else "normal"}" '
                         f'fill="{colour}" font-family="Helvetica, Arial, sans-serif">'
                         f'{html.escape(t)}</text>')
        return "".join(parts)

    def _border_point(self, it, tx, ty):
        cx, cy = it["x"] + it["w"] / 2, it["y"] + it["h"] / 2
        dx, dy = tx - cx, ty - cy
        if dx == 0 and dy == 0:
            return cx, cy
        if it["kind"] == "proc":
            a, b = it["w"] / 2, it["h"] / 2
            t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
        else:
            tx_ = (it["w"] / 2) / abs(dx) if dx else 1e9
            ty_ = (it["h"] / 2) / abs(dy) if dy else 1e9
            t = min(tx_, ty_)
        return cx + dx * t, cy + dy * t

    def to_svg(self, path):
        byid = {i["id"]: i for i in self.items}
        o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
             f'viewBox="0 0 {self.w} {self.h}"><rect width="100%" height="100%" fill="#FFFFFF"/>',
             '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
             'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
             'fill="#475569"/></marker></defs>']
        for it in self.items:
            if it["kind"] == "zone":
                col, dash, sw, tc = it["colour"], ' stroke-dasharray="8 4"', 2, it["colour"]
                if PRO:
                    b = any(w in it["label"] for w in BOUNDARY_WORDS)
                    col, dash, sw, tc = ("#DC2626", ' stroke-dasharray="8 4"', 2, "#B91C1C") if b else ("#64748B", "", 1, "#334155")
                o.append(f'<rect x="{it["x"]}" y="{it["y"]}" width="{it["w"]}" height="{it["h"]}" '
                         f'rx="6" fill="none" stroke="{col}" stroke-width="{sw}"{dash}/>')
                o.append(self._text_svg(dict(it, size=12), cx=it["x"] + 8, top=it["y"] + 16,
                                        anchor="start", colour=tc))
        labels = []
        for e in self.edges:
            a, b = byid[e["src"]], byid[e["tgt"]]
            ax, ay = a["x"] + a["w"] / 2, a["y"] + a["h"] / 2
            bx, by = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
            x1, y1 = self._border_point(a, bx, by)
            x2, y2 = self._border_point(b, ax, ay)
            dash = ' stroke-dasharray="5 4"' if e["dashed"] else ""
            start = ' marker-start="url(#arr)"' if e["both"] else ""
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="#475569" stroke-width="1.4"{dash}{start} marker-end="url(#arr)"/>')
            if e["label"]:
                p = e["pos"]
                labels.append((e["label"], x1 + (x2 - x1) * p, y1 + (y2 - y1) * p))
        for it in self.items:
            k = it["kind"]
            if k == "zone":
                continue
            if k == "text":
                anchor = "start" if it["align"] == "left" else "middle"
                cx = it["x"] if anchor == "start" else it["x"] + it["w"] / 2
                o.append(self._text_svg(dict(it), cx=cx, top=it["y"] + it["size"], anchor=anchor))
                continue
            f, s, fc = self._pal(k)
            if k == "proc":
                o.append(f'<ellipse cx="{it["x"] + it["w"] / 2}" cy="{it["y"] + it["h"] / 2}" '
                         f'rx="{it["w"] / 2}" ry="{it["h"] / 2}" fill="{f}" stroke="{s}" stroke-width="1.5"/>')
            elif k == "store":
                o.append(f'<rect x="{it["x"]}" y="{it["y"]}" width="{it["w"]}" height="{it["h"]}" fill="{f}"/>')
                for yy in (it["y"], it["y"] + it["h"]):
                    o.append(f'<line x1="{it["x"]}" y1="{yy}" x2="{it["x"] + it["w"]}" y2="{yy}" '
                             f'stroke="{s}" stroke-width="2"/>')
            else:
                o.append(f'<rect x="{it["x"]}" y="{it["y"]}" width="{it["w"]}" height="{it["h"]}" '
                         f'rx="8" fill="{f}" stroke="{s}" stroke-width="1.5"/>')
            if k == "note":
                o.append(self._text_svg(it, cx=it["x"] + 8, top=it["y"] + it["size"] + 6, anchor="start"))
            else:
                o.append(self._text_svg(it))
        for lab, x, y in labels:
            lines = self._lines(lab)
            wmax = max(len(t) for t, _ in lines) * 5.4 + 8
            hh = 12.5 * len(lines) + 4
            o.append(f'<rect x="{x - wmax / 2:.1f}" y="{y - hh / 2:.1f}" width="{wmax:.1f}" '
                     f'height="{hh:.1f}" fill="#FFFFFF" fill-opacity="0.92"/>')
            o.append(self._text_svg(dict(label=lab, size=10, x=x - wmax / 2, y=y - hh / 2, w=wmax, h=hh)))
        o.append("</svg>")
        open(path, "w").write("".join(o))
