import html, os, collections
from common import SRC, TOPICS
from knowledge import K
import d_nthu_a,d_nthu_b,d_nthu_c,d_nthu_d,d_nthu_e,d_ext,d_nycu,d_ntu_a,d_ntu_b,d_ntu_c,d_ntu_d
NTHU = d_nthu_a.D+d_nthu_b.D+d_nthu_c.D+d_nthu_d.D+d_nthu_e.D
EXT = d_ext.D; NYCU = d_nycu.D
NTU = d_ntu_a.D+d_ntu_b.D+d_ntu_c.D+d_ntu_d.D
ALL = NTHU+NTU+EXT+NYCU
ids=[p['id'] for p in ALL]; assert len(ids)==len(set(ids)), [i for i in ids if ids.count(i)>1]
TN=dict(TOPICS)
def page_of(p):
    return "nycu.html" if p['src'] and p['src'].startswith('nycu') else f"topic-{p['topic']}.html"
LOC={p['id']:page_of(p) for p in ALL}
for t,items in K.items():
    for _,_,refs in items:
        for r in refs: assert r in LOC, r
CSS=open('base.css').read()+r"""
.prob{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:14px 18px;margin:16px 0;scroll-margin-top:110px}
.prob .meta{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px;font-size:.86rem}
.tag{display:inline-block;padding:2px 9px;border-radius:999px;font-size:.8rem;border:1px solid #30363d;background:#0d1117;color:#c9d1d9}
.tag.d-基礎{border-color:#3ee089;color:#3ee089}.tag.d-研究所程度{border-color:#5eead4;color:#5eead4}.tag.d-進階{border-color:#f0883e;color:#f0883e}
.tag.ext{border-color:#d2a8ff;color:#d2a8ff}.tag.pid{font-family:ui-monospace,monospace}
.prob details{margin-top:10px;border-top:1px dashed #30363d;padding-top:8px}
.prob summary{cursor:pointer;color:#3ee089;font-weight:600}
.prob details p{margin:.55em 0}
.note{color:#f0883e;font-weight:600}.key{display:inline-block;margin-left:6px;color:#3ee089;font-weight:600}
.kbox{background:#11161d;border-left:3px solid #3ee089;padding:10px 14px;margin:12px 0;border-radius:6px}
.kbox h4{margin:0 0 6px;color:#e6edf3}.refs a{margin-right:8px;font-family:ui-monospace,monospace;font-size:.85rem}
table.idx{border-collapse:collapse;width:100%;margin:10px 0}table.idx td,table.idx th{border:1px solid #30363d;padding:6px 8px;vertical-align:top}
table.idx th{background:#161b22}.katex-display{overflow-x:auto;overflow-y:hidden;padding:2px 0}

/* collapsible sticky nav */
.topnav{position:sticky;top:0;z-index:20;background:#010409;border-bottom:1px solid #30363d;padding:0}
.topnav .bar{display:flex;align-items:center;gap:12px;max-width:1180px;margin:0 auto;padding:7px 28px;min-height:54px;box-sizing:border-box}
.topnav .brand{display:flex;flex-direction:column;text-decoration:none!important;border:0!important;background:none!important;padding:0!important;min-width:0;flex:0 1 auto}
.topnav .brand .kicker{font-size:11px;letter-spacing:.11em;color:#3ee089;margin:0;line-height:1.3}
.topnav .brand strong{display:block;font-size:17px;color:#e6edf3;font-weight:700;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.topnav .curpage{color:#8b9bab;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-left:1px solid #30363d;padding-left:12px;min-width:0}
.topnav .navtoggle{margin-left:auto;flex:0 0 auto;cursor:pointer;font:inherit;font-size:14px;color:#e6edf3;background:#161b22;border:1px solid #3ee089;border-radius:20px;padding:6px 14px;line-height:1.3;white-space:nowrap}
.topnav .navtoggle:hover,.topnav.open .navtoggle{background:#21262d}
.topnav .navtoggle:focus-visible{outline:2px solid #5eead4;outline-offset:2px}
.topnav .home{flex:0 0 auto;white-space:nowrap}
.topnav .menu{border-top:1px solid #30363d;background:#0d1117;max-height:70vh;overflow-y:auto;overscroll-behavior:contain}
.topnav .menu[hidden]{display:none}
.topnav .menu .group{display:flex;flex-wrap:wrap;gap:8px;max-width:1180px;margin:0 auto;padding:12px 28px 14px}
.topnav .menu a[aria-current="page"]{background:#238636;color:#fff;border-color:#238636}
.prob,[id]{scroll-margin-top:72px}
/* prevent page-level horizontal overflow: let wide inline math / tables scroll inside their container */
html,body{max-width:100%;overflow-x:clip}
@supports not (overflow-x:clip){html,body{overflow-x:hidden}}
.katex{max-width:100%;overflow-x:auto;overflow-y:hidden}
.katex-display{max-width:100%;overflow-x:auto;overflow-y:hidden}
.page table,table.idx{display:block;max-width:100%;overflow-x:auto}
pre{max-width:100%;overflow-x:auto}
@media(max-width:640px){.topnav .bar{padding:7px 12px;gap:8px}.topnav .curpage{display:none}.topnav .brand strong{font-size:15px}.topnav .menu .group{padding:10px 12px 12px}.topnav .navtoggle{padding:6px 10px;font-size:13px}}
.chips a{display:inline-block;margin:3px 6px 3px 0;font-family:ui-monospace,monospace;font-size:.85rem}
"""
KATEX='''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"
 onload="renderMathInElement(document.body,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false});"></script>'''
NAV_PAGES=[("index.html","首頁"),("knowledge.html","知識總覽"),("years.html","依年份／考試")]+[(f"topic-{t}.html",f"{i+1}. {n.split('（')[0]}") for i,(t,n) in enumerate(TOPICS)]+[("ntu.html","台大轉學考"),("nycu.html","交大大會考（進階）")]
def nav(cur):
    cur_name=dict(NAV_PAGES).get(cur,"")
    links="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{html.escape(n)}</a>' for h,n in NAV_PAGES)
    return f'''<nav class="topnav" aria-label="本站導覽"><div class="bar"><a class="brand" href="index.html"><span class="kicker">CALCULUS NOTES</span><strong>清華生醫院丙組 微積分</strong></a>
<span class="curpage">{html.escape(cur_name)}</span>
<button type="button" class="navtoggle" id="navtoggle" aria-expanded="false" aria-controls="navmenu"><span class="tl">頁面選單</span> <span class="ar" aria-hidden="true">▾</span></button>
<a class="home" href="https://pigon2233.github.io/">← 回主頁</a></div>
<div class="menu" id="navmenu" hidden><div class="group">{links}</div></div></nav>'''
SOURCES_LI="".join(f'<li>{html.escape(v["label"])}：<a href="{html.escape(v["url"])}">原始來源</a>（{html.escape(v["note"])}）' + (f'；本站備份：<a href="{v["local"]}">PDF</a>' if v["local"] else "") + '</li>' for v in SRC.values())
FOOT=f'''<footer class="site" id="refs"><h2>聲明與來源</h2><div class="disclaimer">
<p><strong>免責聲明</strong>：本站是個人整理的學習筆記，僅供教育與自我複習使用，<strong>不是</strong>清華大學、陽明交通大學或任何機構的官方解答。試題著作權屬原出題單位；解答為整理者自行撰寫，可能有誤，請以原卷與官方公告為準。</p>
<p><strong>來源標示</strong>：每一題都標明學校、學年度、考試與題號，並連到原始試卷。清華 111、112、114、115 為清華圖書館官方公開考古題；107–109 取自第三方鏡像（大碩 get.com.tw）；110 取自第三方轉錄（阿摩 yamol），非原卷且部分缺圖；113 學年度清華「試題不公開」。交大題目取自陽明交大微積分教學資訊網。標示「延伸練習・自編，非考古題」者為整理者自編。整理日期 2026-12-09（台北時間）。</p>
<p><strong>聯絡／勘誤</strong>：<a href="mailto:jasonliao1126@gmail.com">jasonliao1126@gmail.com</a></p></div>
<h3>試卷來源</h3><ul>{SOURCES_LI}
<li>清華圖書館考古題索引：<a href="https://www.lib.nthu.edu.tw/library/department/lrs/exam/ls/ls.html">連結</a></li>
<li>清華 115 學年度碩士班招生簡章：<a href="https://adms.site.nthu.edu.tw/p/404-1207-297604.php?Lang=zh-tw">招生公告</a></li>
<li>清華 116 學年度碩士班招生簡章：<a href="https://adms.site.nthu.edu.tw/p/406-1207-317484,r1259.php?Lang=zh-tw">招生公告</a>、<a href="https://adms.site.nthu.edu.tw/var/file/207/1207/img/813069005.pdf">簡章 PDF</a>；生醫學院 116 考科調整公告：<a href="https://cls.site.nthu.edu.tw/p/406-1469-301010,r7381.php?Lang=zh-tw">連結</a></li>
<li>陽明交大微積分會考考古題：<a href="https://calculus.math.nycu.edu.tw/calculusmath/ch/app/folder/39535">連結</a></li>
<li>交叉參考（非逐題來源）：朱式幸福 <a href="https://chu246.blogspot.com/2026/09/115_0299116456.html">115 詳解</a>、<a href="https://chu246.blogspot.com/2026/02/114_4.html">114 詳解</a>、<a href="https://chu246.blogspot.com/2024/03/112_23.html">112 詳解</a></li></ul>
<p>本站：<a href="https://pigon2233.github.io/">pigon2233.github.io</a>　·　儲存庫：<a href="https://github.com/pigon2233/calculus-notes">github.com/pigon2233/calculus-notes</a></p></footer>'''
SCRIPT='''<script>(function(){function o(){var h=decodeURIComponent((location.hash||"").slice(1));if(!h)return;var el=document.getElementById(h);if(!el)return;var d=el.querySelector("details");if(d)d.open=true;el.scrollIntoView();}window.addEventListener("hashchange",o);o();})();
(function(){var nav=document.querySelector(".topnav"),btn=document.getElementById("navtoggle"),menu=document.getElementById("navmenu");if(!nav||!btn||!menu)return;
function set(open){menu.hidden=!open;btn.setAttribute("aria-expanded",open?"true":"false");btn.querySelector(".tl").textContent=open?"收合選單":"頁面選單";btn.querySelector(".ar").textContent=open?"\u25b4":"\u25be";nav.classList.toggle("open",open);}
btn.addEventListener("click",function(e){e.stopPropagation();set(menu.hidden);});
document.addEventListener("click",function(e){if(!menu.hidden&&!nav.contains(e.target))set(false);});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&!menu.hidden){set(false);btn.focus();}});
menu.addEventListener("click",function(e){if(e.target.closest("a"))set(false);});})();</script>'''
def wrap(fn,title,body,desc):
    return f'''<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}｜清華丙組微積分筆記</title><meta name="description" content="{html.escape(desc)}">
<style>{CSS}</style><noscript><style>.topnav .menu[hidden]{{display:block}}.topnav .navtoggle{{display:none}}</style></noscript>{KATEX}</head><body>{nav(fn)}<main>{body}</main>{FOOT}{SCRIPT}</body></html>'''
def src_label(p):
    if p['kind']=='ext': return '<span class="tag ext">延伸練習・自編，非考古題</span>'
    s=SRC[p['src']]
    loc=f' · <a href="{s["local"]}">備份</a>' if s['local'] else ''
    return f'<span class="tag">{html.escape(s["label"])}｜第 {html.escape(p["q"])} 題</span> <a href="{html.escape(s["url"])}">原卷</a>{loc}'
import re as _re
_MATH=_re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])',_re.S)
def esc(t): return _MATH.sub(lambda m:m.group(0).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'),t)
def render(p):
    sol="".join(f"<p>{esc(x)}</p>" for x in p['sol'])
    return f'''<article class="prob" id="{p['id']}"><div class="meta"><span class="tag pid">{p['id']}</span><span class="tag d-{p['diff']}">{p['diff']}</span>{src_label(p)} <span class="tag">{html.escape(TN[p['topic']])}</span></div>
<div class="stmt">{esc(p['stmt'])}</div><details><summary>詳解</summary>{sol}</details></article>'''
def link(i): return f'<a href="{LOC[i]}#{i}">{i}</a>'
def kblock(t):
    out=""
    for h,c,refs in K[t]:
        r=('<div class="refs">用到的題目：'+"".join(link(i) for i in refs)+'</div>') if refs else ''
        out+=f'<div class="kbox"><h4>{esc(h)}</h4><div>{esc(c)}</div>{r}</div>'
    return out
def yearkey(p):
    return (SRC[p['src']]['year'], p['id']) if p['src'] else ('',p['id'])
LEG='<p>難度標籤：<span class="tag d-基礎">基礎</span> 低於考試程度、用來暖身；<span class="tag d-研究所程度">研究所程度</span> 相當於清華丙組考題（本站主要參考基準）；<span class="tag d-進階">進階</span> 難於清華丙組（交大大會考多數題目、部分台大轉學考與延伸題）。</p>'
os.chdir('..')
# topic pages
for i,(t,name) in enumerate(TOPICS):
    nt=sorted([p for p in NTHU if p['topic']==t],key=yearkey,reverse=True)
    ex=[p for p in EXT if p['topic']==t]; ny=[p for p in NYCU if p['topic']==t]
    nt2=sorted([p for p in NTU if p['topic']==t],key=yearkey,reverse=True)
    body=f'''<header class="hero"><div class="kicker">主題 {i+1} / 7</div><h1>{html.escape(name)}</h1><p>清華 {len(nt)} 題 · 台大轉學考 {len(nt2)} 題 · 延伸練習 {len(ex)} 題 · 相關交大大會考（進階）{len(ny)} 題</p>{LEG}</header>
<section id="review"><h2>相關微積分知識</h2>{kblock(t)}</section>
<section id="nthu"><h2>清華丙組考古題（研究所程度）</h2>{"".join(render(p) for p in nt)}</section>
<section id="ntu"><h2>台大轉學考 微積分(B)（介於清華丙組與交大大會考之間）</h2>{"".join(render(p) for p in nt2) or "<p>—</p>"}</section>
<section id="ext"><h2>延伸練習（自編，非考古題）</h2>{"".join(render(p) for p in ex)}</section>
<section id="nycu-rel"><h2>同主題的交大大會考題（進階，另見專區）</h2><p class="chips">{"".join(link(p['id']) for p in ny) or "—"}</p></section>'''
    open(f"topic-{t}.html","w").write(wrap(f"topic-{t}.html",name,body,f"{name}：清華生醫院丙組微積分考古題詳解與相關定理"))
# nycu
def nysec(key,title):
    ps=[p for p in NYCU if p['src']==key]; s=SRC[key]
    return f'<section id="{key}"><h2>{html.escape(s["label"])}</h2><p><a href="{s["url"]}">原卷 PDF</a> · <a href="{s["local"]}">本站備份</a> · {html.escape(s["note"])}</p>{"".join(render(p) for p in ps)}</section>'
body=f'''<header class="hero"><div class="kicker">進階挑戰</div><h1>交大微積分大會考（較難）</h1>
<p>陽明交大大一微積分會考（甲(一)、甲(二)）的題目量大、陷阱多（多選題、反例、逐題判斷），整體<strong>難於清華丙組</strong>，所以獨立成專區，不與清華題混排。清華丙組仍是本站的考試程度基準。</p>{LEG}
<p>收錄：114 學年度 甲(一) 會考 A 卷（20 題）、甲(二) 會考 A 卷（20 題）。每題附官方答案與完整推導。</p></header>
{nysec("nycu114F","")}{nysec("nycu114S","")}'''
open("nycu.html","w").write(wrap("nycu.html","交大微積分大會考（進階）",body,"陽明交大微積分甲會考 114 學年度題目詳解（進階挑戰）"))
# ntu page
secs=""
for key in ["ntu115","ntu114","ntu113","ntu112","ntu111","ntu109"]:
    ps=[p for p in NTU if p['src']==key]; sv=SRC[key]
    rowsn="".join(f'<tr><td>{link(p["id"])}</td><td>第 {html.escape(p["q"])} 題</td><td><span class="tag d-{p["diff"]}">{p["diff"]}</span></td><td><a href="{LOC[p["id"]]}">{html.escape(TN[p["topic"]])}</a></td></tr>' for p in ps)
    secs+=f'<section id="{key}"><h2>{html.escape(sv["label"])}</h2><p><a href="{sv["url"]}">原卷 PDF（台大官方）</a> · <a href="{sv["local"]}">本站備份</a> · {len(ps)} 題</p><table class="idx"><tr><th>編號</th><th>題號</th><th>難度</th><th>主題（點入看詳解）</th></tr>{rowsn}</table></section>'
body=f'''<header class="hero"><div class="kicker">題源</div><h1>台大轉學考 微積分(B)</h1>
<p>國立臺灣大學轉學生招生考試「微積分(B)」（理工、生農等學系共用）109、111–115 學年度，共 {len(NTU)} 題。難度大致在清華丙組與交大大會考之間：題型標準、需要完整推導，是補足題量的主力。題目依主題放在各主題頁，下表可直接跳到每一題的詳解。</p>
<p>來源：<a href="https://exam.lib.ntu.edu.tw/undergra/term/223">國立臺灣大學考古題網・轉學考試題</a>（官方，只提供試題、無解答；詳解為本站自寫）。114 年第 6 題 (a)–(d) 依賴圖形、109 年 PART 2 未收錄。</p>{LEG}</header>{secs}'''
open("ntu.html","w").write(wrap("ntu.html","台大轉學考 微積分(B)",body,"台大轉學考微積分(B) 111–115 詳解索引"))
# knowledge overview
body='<header class="hero"><div class="kicker">相關微積分知識</div><h1>知識總覽</h1><p>每個主題的定義、定理（含條件）、技巧與常見陷阱；每一條都連到用到它的題目。</p></header>'
for i,(t,name) in enumerate(TOPICS):
    body+=f'<section id="k-{t}"><h2><a href="topic-{t}.html">{i+1}. {html.escape(name)}</a></h2>{kblock(t)}</section>'
open("knowledge.html","w").write(wrap("knowledge.html","知識總覽",body,"微積分定理與技巧總覽"))
# years
grp=collections.OrderedDict()
for key in SRC:
    grp[key]=[p for p in ALL if p['src']==key]
rows=""
for key,ps in grp.items():
    s=SRC[key]
    rows+=f'<tr><td><a href="{s["url"]}">{html.escape(s["label"])}</a><br><small>{html.escape(s["note"])}</small></td><td>{len(ps)}</td><td class="chips">{"".join(link(p["id"]) for p in ps)}</td></tr>'
rows+=f'<tr><td>延伸練習（自編，非考古題）</td><td>{len(EXT)}</td><td class="chips">{"".join(link(p["id"]) for p in EXT)}</td></tr>'
body=f'''<header class="hero"><div class="kicker">索引</div><h1>依年份／考試</h1><p>清華 113 學年度試題不公開；110 學年度只有第三方轉錄，缺 7(A)、8、10 題。</p></header>
<table class="idx"><tr><th>考試</th><th>題數</th><th>題目</th></tr>{rows}</table>'''
open("years.html","w").write(wrap("years.html","依年份／考試",body,"依年份與考試索引"))
# index
cnt=collections.Counter(p['diff'] for p in ALL)
tl="".join(f'<li><a href="topic-{t}.html">{i+1}. {html.escape(n)}</a>（清華 {sum(1 for p in NTHU if p["topic"]==t)}、台大 {sum(1 for p in NTU if p["topic"]==t)}、延伸 {sum(1 for p in EXT if p["topic"]==t)}、交大 {sum(1 for p in NYCU if p["topic"]==t)}）</li>' for i,(t,n) in enumerate(TOPICS))
yl="".join(f'<li><a href="years.html">{html.escape(SRC[k]["label"])}</a>：{len(v)} 題</li>' for k,v in grp.items())
body=f'''<header class="hero"><div class="kicker">CALCULUS NOTES</div><h1>清華生醫院丙組 微積分考古題詳解</h1>
<p>國立清華大學 生命科學暨醫學院碩士班 丙組（計算生物與人工智慧組，代碼 0506）微積分考古題：每題都有逐步詳解並點名使用的定理，依主題整理相關知識。另附自編延伸練習，以及難度更高的交大微積分大會考專區。</p>
<p>共 {len(ALL)} 題：清華丙組 {len(NTHU)}、台大轉學考微積分(B) {len(NTU)}、延伸練習 {len(EXT)}、交大大會考 {len(NYCU)}。台大轉學考難度介於清華丙組與交大大會考之間，用來補足題量（<a href="ntu.html">台大題目索引</a>）。</p>{LEG}</header>
<section id="rule"><h2>考試科目（依年度，以官方簡章為準）</h2>
<ul><li><strong>116 學年度</strong>（筆試 2027 年 1 月 27 日，星期三）：生醫學院各組考科由 2 科改為 1 科；丙組為「選考科目(一)」<strong>任選一科：微積分(0601)、近代物理(0602)、統計學(0603)</strong>，統計學可用指定計算器。來源：<a href="https://adms.site.nthu.edu.tw/var/file/207/1207/img/813069005.pdf">清華 116 碩士班考試入學招生簡章</a>（丙組分則，第 17 頁）、<a href="https://cls.site.nthu.edu.tw/p/406-1469-301010,r7381.php?Lang=zh-tw">生醫學院 116 考科調整公告</a>。</li>
<li><strong>115 學年度</strong>：微積分(0601) 為必考，另加選考科目一科（近代物理 0602、物理化學 0603、統計學 0604 擇一）。來源：<a href="https://adms.site.nthu.edu.tw/p/404-1207-297604.php?Lang=zh-tw">清華 115 招生公告與簡章</a>。</li>
<li>五個研究所（分子與細胞生物、分子醫學、生物資訊與結構生物、生物科技、系統神經科學）聯合招生，錄取後依志願分發。</li></ul></section>
<section id="by-topic"><h2>依主題</h2><ol>{tl}</ol><p><a href="knowledge.html">→ 相關微積分知識總覽</a></p></section>
<section id="by-year"><h2>依年份／考試</h2><ul>{yl}<li>延伸練習（自編，非考古題）：{len(EXT)} 題</li></ul><p><a href="years.html">→ 完整題號索引</a> · <a href="nycu.html">→ 交大大會考（進階）專區</a></p></section>
<section id="notes"><h2>歧義與轉錄備註</h2><ul>
<li>{link("N114-5")}：題面 \\(x\\in[\\frac18,\\frac12]\\) 與所求 \\(g(\\pi^2/72)\\) 矛盾，判斷為筆誤（應為 \\([\\frac18,1]\\)），依出題意圖作答。</li>
<li>{link("N111-1B")}：題面未說 \\(g\\) 連續；不連續時為假（附反例），連續時為真（附證明）。</li>
<li>{link("N112-1A")}：題面未要求在 0 連續，照字面為假。</li>
<li>{link("N114-4")}：題面未寫 \\(x,y,z>0\\)；不加此假設則無最大值。</li>
<li>{link("Y114F-F1B")}：交大官方答案檔 \\(a\\) 的負號遺失，正確為 \\(a=-\\frac54\\)。</li>
<li>107–109 為第三方鏡像、110 為第三方轉錄（缺 7(A)、8、10）；掃描卷為逐題人工轉錄，請對照原卷。數值答案多已用數值計算驗證（解答中註明）。</li></ul></section>'''
open("index.html","w").write(wrap("index.html","首頁",body,"清華生醫院丙組微積分考古題詳解、相關知識與交大大會考進階題"))
print("total",len(ALL),"nthu",len(NTHU),"ext",len(EXT),"nycu",len(NYCU))
c=collections.Counter((p['src'] or 'ext',p['diff']) for p in ALL)
for k in sorted(c): print(k,c[k])
