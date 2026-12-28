import os
import re, sys
src = os.path.dirname(os.path.abspath(__file__)) + "/"
base = open(src + "01-new-request.html", encoding="utf-8").read()
def build(out, title, sub, cur, active, body_file, css_file):
    cur = int(cur)
    s = base
    s = re.sub(r"<title>.*?</title>", "<title>" + title + "</title>", s)
    s = re.sub(r"<style>.*?</style>", "<style>" + open(css_file, encoding="utf-8").read() + "</style>", s, flags=re.S)
    s = re.sub(r"<h1>.*?</h1><div class=\"sub\">.*?</div>", "<h1>" + title + "</h1><div class=\"sub\">" + sub + "</div>", s)
    names = ["إنشاء الطلب", "الشخصيات والأماكن", "السيناريو والستوري بورد", "الإنتاج النهائي"]
    nums = ["١","٢","٣","٤"]
    st = '<div class="steps">' + "".join(
        '<div class="step %s"><b>%s</b>%s</div>' % ("done" if i+1 < cur else "on" if i+1 == cur else "", "✓" if i+1 < cur else nums[i], n)
        for i, n in enumerate(names)) + "</div>"
    s = re.sub(r'<div class="steps">.*?</div></header>', st + "</header>", s, flags=re.S)
    keys = ["new", "projects", "chars", "story", "final", "lib"]
    for k in keys:
        s = s.replace('class="nav on"', 'class="nav"').replace('class="nav "', 'class="nav"')
    labels = {"new":"إنشاء طلب جديد","chars":"الشخصيات والأماكن","story":"السيناريو والستوري بورد","final":"الإنتاج النهائي"}
    s = s.replace('<div class="nav"><i></i>' + labels[active], '<div class="nav on"><i></i>' + labels[active])
    body = open(body_file, encoding="utf-8").read()
    s = re.sub(r'<section class="content">.*</section>\s*</main>', '<section class="content">' + body + '</section>\n</main>', s, flags=re.S)
    open(src + out, "w", encoding="utf-8").write(s)
if __name__ == "__main__":
    build(*sys.argv[1:])
