import os
import sys, re
SRC = os.path.dirname(os.path.abspath(__file__)) + "/"
BASE = open(SRC + "base.css", encoding="utf-8").read()

ICONS = {
 "today": '<path d="M4 5h16v15H4z"/><path d="M4 10h16M8 3v4M16 3v4"/><path d="M8 14h3M13 14h3M8 17h3"/>',
 "brands": '<path d="M4 20V9l8-5 8 5v11"/><path d="M9 20v-6h6v6"/>',
 "health": '<path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
 "plan": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M7 14h4M7 17h7"/>',
 "produce": '<path d="M12 3l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/><path d="M19 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
 "library": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-9 9"/>',
 "catalog": '<path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7"/><path d="M12 11v10"/>',
 "review": '<path d="M9 4h6v3H9z"/><path d="M7 5H5v16h14V5h-2"/><path d="M9 13l2 2 4-4"/>',
 "inbox": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 "analytics": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "ads": '<path d="M3 10v4h4l7 4V6l-7 4z"/><path d="M18 9a4 4 0 010 6"/>',
 "log": '<path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7M9 8h3"/>',
}
NAV_MAIN = [("today","لوحة اليوم",""),("brands","البراندات والحسابات",""),("health","صحة الحسابات","٣"),
 ("plan","خطة المحتوى والتقويم",""),("produce","إنتاج المحتوى",""),("library","مكتبة الوسائط",""),("catalog","الكتالوج والعروض","")]
NAV_OPS = [("review","المراجعة والاعتماد","٧"),("inbox","صندوق الوارد","١٢"),("analytics","التحليلات",""),("ads","الإعلانات",""),("log","سجل النشاط","")]

BRANDS = [("nem","نمدار","#2F5BEA"),("tot","توتي ستور","#E0567A"),("wah","واحة العناية","#0E9488")]

def nav(active):
    out = []
    for item in NAV_MAIN + [None] + NAV_OPS:
        if item is None:
            out.append('<div class="lbl">المتابعة والنتائج</div>'); continue
        key,label,cnt = item
        if False:
            out.append('<div class="lbl">المتابعة والنتائج</div>'); continue
        c = '<span class="cnt%s">%s</span>' % (" hot" if key=="inbox" else "", cnt) if cnt else ""
        out.append('<div class="nav%s"><svg viewBox="0 0 24 24">%s</svg>%s%s</div>' % (" on" if key==active else "", ICONS[key], label, c))
    return "\n".join(out)

def sidebar(active, brand):
    items = []
    for k,n,col in BRANDS:
        items.append('<div class="bitem%s"><span class="bdot" style="background:%s"></span>%s</div>' % (" on" if brand==k else "", col, n))
    return '''<aside class="side">
 <div class="logo"><div class="mark"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 4v2M20 12h-2"/></svg></div><div><b>مركز المحتوى</b><span>إدارة السوشيال ميديا</span></div></div>
 %s
 <div class="lbl">البراندات</div>
 %s
 <div class="user"><div class="avatar">أ</div><div><b>أحمد محمود</b><span>يعتمد كل نشر ورد</span></div></div>
</aside>''' % (nav(active), "\n".join(items))

def scope(brand):
    s = ['<div class="s all%s">كل البراندات</div>' % (" on" if brand=="all" else "")]
    for k,n,col in BRANDS:
        s.append('<div class="s%s"><span class="bdot" style="background:%s;width:11px;height:11px;border-radius:4px"></span>%s</div>' % (" on" if brand==k else "", col, n))
    return '<div class="scope">%s</div>' % "".join(s)

BAR = {"all":"linear-gradient(to left,#2F5BEA 0 33.3%,#E0567A 33.3% 66.6%,#0E9488 66.6%)",
       "nem":"#2F5BEA","tot":"#E0567A","wah":"#0E9488"}

def page(title, sub, active, brand, body, extra_css=""):
    return '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>%s</title>
<style>%s
%s</style></head><body><div class="app">
%s
<main class="main">
 <header class="top"><div><h1>%s</h1><div class="sub">%s</div></div><div class="spacer"></div>%s<div class="lang">EN</div></header>
 <div class="brandbar" style="background:%s"></div>
 <section class="content">
%s
 </section>
</main></div></body></html>''' % (title, BASE, extra_css, sidebar(active, brand), title, sub, scope(brand), BAR[brand], body)

if __name__ == "__main__":
    name, title, sub, active, brand, body_file, css_file = sys.argv[1:8]
    extra = open(SRC + css_file, encoding="utf-8").read()
    body = open(SRC + body_file, encoding="utf-8").read()
    open(SRC + name, "w", encoding="utf-8").write(page(title, sub, active, brand, body, extra))
