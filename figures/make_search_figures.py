"""Search flow figures (Style B) for the Search tab of rag-checklist.html.

    python3 figures/make_search_figures.py
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/.claude/skills/research-paper/scripts"))
from drawio_lib import Fig  # noqa: E402
import drawio_system as ds  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
# One colour per article, the same in every figure, so an article can be followed across flows.
ART = {"Đ46": "#f4a6a6", "Đ35": "#f9c78b", "Đ47": "#a3d69e", "Đ36": "#9cc3f0"}
GREY = "#555555"
DOWN = {"exit": (0.5, 1), "entry": (0.5, 0)}
SIDE = {"exit": (1, 0.5), "entry": (0, 0.5)}
QUERY = "“người lao động nghỉ việc có được trợ cấp không”"


def chip(g, x, y, name, w=56):
    return g.raw(x, y, w, 26, f"<b>{name}</b>", f"rounded=1;arcSize=20;html=1;fontFamily=Helvetica;fontSize=12;"
                                                f"fillColor={ART.get(name, '#ffffff')};strokeColor={GREY};strokeWidth=1;")


def bars(g, x, y, rows, top, title):
    """Ranked list: article chip, a bar as long as its score, the score."""
    g.text(x, y, 260, 20, title, 12, GREY, align="left")
    for k, (name, score) in enumerate(rows):
        yy = y + 28 + k * 34
        g.text(x, yy, 20, 26, f"{k + 1}", 12, GREY)
        chip(g, x + 22, yy, name)
        w = 130 * score / top
        g.raw(x + 88, yy + 6, w, 14, "", f"html=1;fillColor={ART[name]};strokeColor={GREY};strokeWidth=1;")
        g.text(x + 94 + w, yy, 50, 26, f"{score}", 12, GREY, align="left")


def ranked(g, x, y, title, rows, role="io", w=220):
    """A titled list of article chips in a dashed frame; rows are (name, grey note)."""
    h = 70 + len(rows) * 34
    grp = g.group(x, y, w, h)
    ds.box(g, x + 15, y + 12, w - 30, 36, title, role)
    for k, (name, extra) in enumerate(rows):
        yy = y + 60 + k * 34
        g.text(x + 15, yy, 20, 26, f"{k + 1}", 12, GREY)
        chip(g, x + 37, yy, name)
        g.text(x + 100, yy, w - 105, 26, extra, 12, GREY, align="left")
    return grp


def overview():
    g = Fig("search-0-overview")
    g.group(300, 0, 480, 260, "Hybrid search")
    q = ds.box(g, 20, 100, 150, 56, "Query", "io")
    j = ds.dot(g, 200, 128)
    ft = ds.box(g, 320, 40, 190, 56, "Full-text (BM25)")
    vec = ds.box(g, 320, 170, 190, 56, "Vector", "pre")
    rrf = ds.box(g, 590, 100, 160, 56, "RRF", "core")
    sem = ds.box(g, 900, 100, 190, 56, "Semantic ranker", "pre")
    top = ds.box(g, 1160, 100, 160, 56, "Top-k", "io")
    ds.arrow(g, q, j, head=False)
    ds.arrow(g, j, ft, "từ khóa", points=[(200, 68)], entry=(0, 0.5), label_pos=0.45)
    ds.arrow(g, j, vec, "nghĩa", points=[(200, 198)], entry=(0, 0.5), label_pos=0.45)
    ds.arrow(g, ft, rrf, points=[(670, 68)], exit=(1, 0.5), entry=(0.5, 0))
    ds.arrow(g, vec, rrf, points=[(670, 198)], exit=(1, 0.5), entry=(0.5, 1))
    ds.arrow(g, rrf, sem, "top 50", **SIDE)
    ds.arrow(g, sem, top, **SIDE)
    g.save(OUT)
    g.export(OUT)


def fulltext():
    g = Fig("search-1-fulltext")
    X, W, H = 20, 200, 52
    q = ds.box(g, X, 20, W, H, "Query", "io")
    ds.side_notes(g, X, 20, W, H, [QUERY])
    an = ds.box(g, X, 140, W, H, "Analyzer")
    # Tokens beside the arrow out of the analyzer.
    for k, t in enumerate("người lao động nghỉ việc có được trợ cấp không".split()):
        g.raw(X + W / 2 + 20 + k * 50, 225, 46, 24, t, "rounded=1;html=1;fontFamily=Helvetica;fontSize=12;"
                                                     f"fillColor=#ffffff;strokeColor={GREY};strokeWidth=1;")
    g.text(X + W / 2 + 20, 252, 200, 18, "token", 12, GREY, align="left")
    idx = ds.cyl(g, X, 300, W, 80, "Inverted index")
    for k, (t, arts) in enumerate([("trợ", ["Đ46", "Đ47"]), ("cấp", ["Đ46", "Đ47"]), ("nghỉ", ["Đ35", "Đ46"]),
                                   ("động", ["Đ35", "Đ36", "Đ46", "Đ47"])]):
        yy = 286 + k * 30
        g.raw(X + W + 30, yy, 46, 24, t, "rounded=1;html=1;fontFamily=Helvetica;fontSize=12;fillColor=#ffffff;"
                                         f"strokeColor={GREY};strokeWidth=1;")
        g.text(X + W + 80, yy, 20, 24, "→", 12, GREY)
        for i, a in enumerate(arts):
            chip(g, X + W + 104 + i * 62, yy - 1, a)
    bm = ds.box(g, X, 460, W, H, "BM25")
    ds.side_notes(g, X, 460, W, H, ["từ hiếm (trợ, cấp) nặng hơn từ có ở mọi điều (động)"])
    res = ds.box(g, X, 580, W, H, "Kết quả full-text", "io")
    bars(g, X + W + 30, 560, [("Đ46", 12.4), ("Đ35", 9.8), ("Đ47", 8.1)], 12.4, "điểm BM25, không giới hạn trên")
    for a, b in [(q, an), (an, idx), (idx, bm), (bm, res)]:
        ds.arrow(g, a, b, **DOWN)
    g.save(OUT)
    g.export(OUT)


def vector():
    g = Fig("search-2-vector")
    X, W, H = 20, 200, 52
    q = ds.box(g, X, 20, W, H, "Query", "io")
    ds.side_notes(g, X, 20, W, H, [QUERY])
    emb = ds.box(g, X, 140, W, H, "Embedding model", "pre")
    ds.side_notes(g, X, 140, W, H, ["Azure AI Foundry"])
    ds.tensor(g, X + W / 2 + 20, 222, 10, 1, col_label="1 vector, d dims")
    idx = ds.cyl(g, X, 330, W, 80, "Vector index")
    # Meaning space: the query star, its nearest chunks inside the dashed circle, the rest far away.
    px, py = X + W + 40, 290
    g.raw(px, py, 260, 170, "", "rounded=1;arcSize=4;html=1;fillColor=#fcfcfc;strokeColor=#bbbbbb;")
    g.raw(px + 40, py + 25, 130, 120, "", f"ellipse;html=1;dashed=1;fillColor=none;strokeColor={GREY};")
    g.raw(px + 93, py + 73, 24, 24, "", "rhombus;html=1;fillColor=#ece0fc;strokeColor=#9b6cf0;strokeWidth=1.5;")
    g.text(px + 120, py + 75, 50, 20, "query", 11, "#9b6cf0", align="left")
    for a, cx, cy in [("Đ47", 62, 40), ("Đ46", 120, 105), ("Đ36", 55, 108)]:
        g.raw(px + cx, py + cy, 14, 14, "", f"ellipse;html=1;fillColor={ART[a]};strokeColor={GREY};")
        g.text(px + cx + 14, py + cy - 4, 36, 20, a, 11, GREY, align="left")
    for cx, cy in [(200, 30), (225, 80), (190, 140), (15, 15), (230, 150), (15, 150)]:
        g.raw(px + cx, py + cy, 12, 12, "", "ellipse;html=1;fillColor=#e0e0e0;strokeColor=#9a9a9a;")
    g.text(px, py + 172, 260, 18, "gần nhau = giống nghĩa, không cần trùng chữ", 12, GREY)
    res = ds.box(g, X, 540, W, H, "Kết quả vector", "io")
    bars(g, X + W + 30, 520, [("Đ47", 0.86), ("Đ46", 0.84), ("Đ36", 0.79)], 1.0, "độ giống, từ 0 đến 1")
    for a, b in [(q, emb), (emb, idx), (idx, res)]:
        ds.arrow(g, a, b, **DOWN)
    g.save(OUT)
    g.export(OUT)


def rrf():
    g = Fig("search-3-rrf")
    s = '<font color="#C62828"><s>{}</s></font>'
    ft = ranked(g, 20, 0, "Full-text", [("Đ46", s.format("12.4")), ("Đ35", s.format("9.8")), ("Đ47", s.format("8.1"))])
    vec = ranked(g, 20, 210, "Vector", [("Đ47", s.format("0.86")), ("Đ46", s.format("0.84")), ("Đ36", s.format("0.79"))],
                 "pre")
    r = ds.box(g, 350, 172, 160, 56, "RRF", "core")
    ds.arrow(g, ft, r, "chỉ lấy hạng", points=[(430, 86)], exit=(1, 0.5), entry=(0.5, 0), label_pos=-0.3)
    ds.arrow(g, vec, r, "chỉ lấy hạng", points=[(430, 296)], exit=(1, 0.5), entry=(0.5, 1), label_pos=-0.3)
    out = ranked(g, 600, 97, "Kết quả hybrid", [("Đ46", "hạng 1 + 2"), ("Đ47", "hạng 3 + 1"), ("Đ35", "hạng 2 + –"),
                                                 ("Đ36", "hạng – + 3")], w=240)
    ds.arrow(g, r, out, **SIDE)
    g.save(OUT)
    g.export(OUT)


def rerank():
    g = Fig("search-4-rerank")
    hyb = ranked(g, 20, 20, "Kết quả hybrid", [("Đ46", ""), ("Đ47", ""), ("Đ35", ""), ("Đ36", "")], w=170)
    g.text(35, 232, 150, 20, "… tới top 50", 12, GREY, align="left")
    sem = ds.box(g, 290, 95, 190, 56, "Semantic ranker", "pre")
    g.text(270, 161, 230, 20, "đọc query + nội dung chunk", 12, GREY)
    out = ranked(g, 560, 20, "Xếp lại", [("Đ46", ""), ("Đ35", ""), ("Đ47", ""), ("Đ36", "")], w=260)
    for k, (a, sc) in enumerate([("Đ46", 3.6), ("Đ35", 3.1), ("Đ47", 2.2), ("Đ36", 1.4)]):
        yy = 80 + k * 34
        w = 90 * sc / 4
        g.raw(660, yy + 6, w, 14, "", f"html=1;fillColor={ART[a]};strokeColor={GREY};strokeWidth=1;")
        g.text(666 + w, yy, 40, 26, f"{sc}", 12, GREY, align="left")
    g.text(675, 228, 150, 20, "điểm liên quan 0–4", 12, GREY, align="left")
    g.raw(568, 74, 244, 108, "", "rounded=1;arcSize=8;html=1;fillColor=none;strokeColor=#d99a00;strokeWidth=2;dashed=1;")
    ret = ds.box(g, 980, 95, 180, 56, "Retriever agent", "new")
    ds.arrow(g, hyb, sem, **SIDE)
    ds.arrow(g, sem, out, **SIDE)
    ds.arrow(g, out, ret, "top-k (k = 3)", **SIDE)
    g.save(OUT)
    g.export(OUT)


if __name__ == "__main__":
    overview()
    fulltext()
    vector()
    rrf()
    rerank()
