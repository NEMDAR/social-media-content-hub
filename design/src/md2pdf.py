import re, html, sys

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

def convert(md):
    lines = md.split("\n")
    out = []
    i = 0
    in_code = False
    code = []
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            if in_code:
                out.append("<pre>" + html.escape("\n".join(code)) + "</pre>")
                code = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code.append(ln)
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            body = [c for c in cells if not all(re.fullmatch(r":?-+:?", x) for x in c)]
            t = ["<table><thead><tr>" + "".join("<th>" + inline(c) + "</th>" for c in body[0]) + "</tr></thead><tbody>"]
            for r in body[1:]:
                t.append("<tr>" + "".join("<td>" + inline(c) + "</td>" for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        m = re.match(r"^(#{1,3}) (.*)", ln)
        if m:
            n = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n))
        elif ln.strip() == "---":
            out.append("<hr>")
        elif re.match(r"^\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append("<li>" + inline(re.sub(r"^\d+\. ", "", lines[i])) + "</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        elif ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append("<li>" + inline(lines[i][2:]) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif ln.strip():
            out.append("<p>" + inline(ln) + "</p>")
        i += 1
    return "\n".join(out)

CSS = """
@font-face{font-family:'Cairo';src:local('Cairo');font-weight:200 1000;}
@page{size:A4;margin:16mm 14mm 18mm}
body{font-family:'Cairo',sans-serif;direction:rtl;color:#1B1D26;font-size:11.5pt;line-height:1.75}
h1{font-size:22pt;font-weight:800;margin:0 0 10px;padding-bottom:8px;border-bottom:3px solid #F2B33D}
h2{font-size:15pt;font-weight:800;margin:20px 0 8px;color:#171A24}
h3{font-size:12.5pt;font-weight:800;margin:14px 0 6px}
p{margin:4px 0}
hr{border:0;border-top:1px solid #E6E2DA;margin:12px 0}
table{width:100%;border-collapse:collapse;margin:8px 0 12px;font-size:10pt;page-break-inside:auto}
tr{page-break-inside:avoid}
th{background:#171A24;color:#fff;font-weight:800;text-align:right;padding:6px 8px}
td{border-bottom:1px solid #E6E2DA;padding:5px 8px;vertical-align:top}
td:first-child{white-space:nowrap}
code{unicode-bidi:isolate}
tbody tr:nth-child(even) td{background:#F8F6F2}
code{font-family:'Cairo',sans-serif;background:#F3F1EC;padding:0 4px;border-radius:4px;direction:ltr;unicode-bidi:embed}
ul,ol{margin:4px 0 8px;padding-right:22px}
pre{direction:ltr;text-align:left;background:#F8F6F2;border:1px solid #E6E2DA;border-radius:8px;padding:10px;font-size:8.5pt;white-space:pre-wrap}
img.diagram{width:100%;margin-top:8px;border:1px solid #E6E2DA;border-radius:8px}
"""

src, dst, title = sys.argv[1], sys.argv[2], sys.argv[3]
md = open(src, encoding="utf-8").read()
extra = ""
if len(sys.argv) > 4:
    extra = '<h2>المخطط المصوّر</h2><img class="diagram" src="%s">' % sys.argv[4]
doc = "<!doctype html><html lang='ar' dir='rtl'><head><meta charset='utf-8'><title>%s</title><style>%s</style></head><body>%s%s</body></html>" % (html.escape(title), CSS, convert(md), extra)
open(dst, "w", encoding="utf-8").write(doc)
