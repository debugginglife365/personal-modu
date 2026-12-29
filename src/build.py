#!/usr/bin/env python3
"""apps.json 한 곳의 목록으로 시안 A, B, C 와 compare.html 을 만든다.

앱을 늘릴 때: apps.json 에 한 항목을 더하고 icons/ 에 128px PNG 를 넣은 뒤 다시 실행한다.
빌드할 때 gh api 로 읽은 최신 버전과 .exe 직접 주소를 HTML 에 적는다. 그래서 JS 가 꺼져 있거나
API 한도를 넘겨도 바로 받을 수 있다. 화면의 API 호출은 더 새 버전이 있을 때만 값을 바꾼다.
"""
import base64
import html
import io
import json
import re
import subprocess
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / "docs"
APPS = json.loads((SRC / "apps.json").read_text(encoding="utf-8"))
e = html.escape


def latest_release(repo):
    """최신 릴리스의 (버전, 설치 파일 주소). 못 읽으면 빌드를 멈춘다."""
    out = subprocess.run(["gh", "api", f"repos/{repo}/releases/latest"], check=True, capture_output=True, text=True).stdout
    rel = json.loads(out)
    exe = [x for x in rel["assets"] if x["name"].lower().endswith(".exe")]
    pick = next((x for x in exe if "-setup-" in x["name"].lower()), exe[0] if exe else None)
    if not pick:
        raise SystemExit(f"{repo}: 최신 릴리스에 .exe 가 없음")
    return re.sub(r"^v", "", rel["tag_name"]), pick["browser_download_url"]


def android_release(repo, prefix):
    """휴대폰판은 latest 로 표시하지 않으므로 태그 머리말로 찾는다. (버전, apk 주소)"""
    out = subprocess.run(["gh", "api", f"repos/{repo}/releases?per_page=50"], check=True, capture_output=True, text=True).stdout
    found = []
    for rel in json.loads(out):
        tag = rel["tag_name"]
        apk = [x for x in rel["assets"] if x["name"].lower().endswith(".apk")]
        if tag.startswith(prefix) and apk and not rel["draft"]:
            ver = tag[len(prefix):]
            found.append((tuple(int(n) for n in ver.split(".")), ver, apk[0]["browser_download_url"]))
    if not found:
        raise SystemExit(f"{repo}: {prefix} 릴리스에 .apk 가 없음")
    _, ver, url = max(found)
    return ver, url


for _a in APPS:
    _a["ver"], _a["url"] = latest_release(_a["repo"])
    if _a.get("android"):
        _a["apk_ver"], _a["apk_url"] = android_release(_a["repo"], _a["android"])


def mac_release(repo, prefix):
    """Mac판도 latest 로 표시하지 않는다. (버전, zip 주소)"""
    out = subprocess.run(["gh", "api", f"repos/{repo}/releases?per_page=50"], check=True, capture_output=True, text=True).stdout
    found = []
    for rel in json.loads(out):
        tag = rel["tag_name"]
        files = [x for x in rel["assets"] if x["name"].lower().endswith(".zip")]
        if tag.startswith(prefix) and files and not rel["draft"]:
            ver = tag[len(prefix):]
            found.append((tuple(int(n) for n in ver.split(".")), ver, files[0]["browser_download_url"]))
    if not found:
        raise SystemExit(f"{repo}: {prefix} 릴리스에 .zip 이 없음")
    _, ver, url = max(found)
    return ver, url


for _a in APPS:
    if _a.get("mac"):
        _a["mac_ver"], _a["mac_url"] = mac_release(_a["repo"], _a["mac"])


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


DARK_VARS = """
 --ad-bg:#000;--ad-card:#1c1c1e;--ad-fill:#2c2c2e;--ad-line:#38383a;--ad-text:#fff;--ad-sub:#98989f;
 --ad-blue:#0a6cd6;--link:#409cff;--warn:#ff9f0a;color-scheme:dark;
"""

BASE_CSS = """
:root{
 --ad-font:-apple-system,BlinkMacSystemFont,"ModuSans","Pretendard","Noto Sans KR",system-ui,sans-serif;
 --ad-bg:#f2f2f7;--ad-card:#fff;--ad-fill:#e6e6eb;--ad-line:#e0e0e5;--ad-text:#1c1c1e;--ad-sub:#6c6c70;
 --ad-blue:#0066d6;--on-accent:#fff;--link:#0066d6;--warn:#9a5700;
 --ad-r-card:22px;--ad-r-box:14px;--ad-r-pill:999px;color-scheme:light;
}
[data-theme=dark]{""" + DARK_VARS + """}
@media(prefers-color-scheme:dark){
 :root:not([data-theme]){""" + DARK_VARS + """}
 :root:not([data-theme]) .icon{filter:drop-shadow(0 0 1px var(--ad-sub))}
}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--ad-bg);color:var(--ad-text);font-family:var(--ad-font);line-height:1.5;word-break:keep-all;overflow-wrap:anywhere;-webkit-font-smoothing:antialiased;-webkit-text-size-adjust:100%}
.wrap{max-width:var(--w);margin:0 auto;padding:24px 16px 40px}
header{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:24px}
h1{font-size:32px;font-weight:800;line-height:1.2}
header p{color:var(--ad-sub);font-size:15px;margin-top:4px;text-wrap:balance}
[data-theme=dark] .icon{filter:drop-shadow(0 0 1px var(--ad-sub))}
.nb{white-space:nowrap}
h2{font-size:18px;font-weight:600;line-height:1.35}
.theme{flex:none;width:44px;height:44px;border:0;border-radius:var(--ad-r-pill);background:var(--ad-fill);color:var(--ad-text);display:grid;place-items:center;cursor:pointer}
.theme svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.theme .sun,[data-theme=dark] .theme .moon{display:none}
[data-theme=dark] .theme .sun{display:block}
.theme[hidden]{display:none}
a{color:var(--link);text-decoration:none}
a:hover{text-decoration:underline}
:focus-visible{outline:2px solid var(--ad-blue);outline-offset:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 24px;border-radius:var(--ad-r-pill);background:var(--ad-blue);color:var(--on-accent);font-size:15px;font-weight:600;white-space:nowrap}
.btn:hover{text-decoration:none;filter:brightness(.9)}
.btn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.desc{color:var(--ad-sub);font-size:14px}
.meta{font-size:13px;color:var(--ad-sub);display:flex;flex-wrap:wrap;gap:0 12px;align-items:center;font-variant-numeric:tabular-nums}
.meta a{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px}
.note{color:var(--warn);font-size:13px;font-weight:600}
footer{margin-top:24px;color:var(--ad-sub);font-size:13px;padding:0 4px}
"""

HEAD_JS = """
(function(){var t;try{t=localStorage.getItem('modu-theme')}catch(x){}
if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';
document.documentElement.dataset.theme=t;document.documentElement.classList.add('js')})();
"""

# 더 새 릴리스가 있으면 바꾼다. 실패하면 HTML 에 적힌 버전과 주소가 그대로 남는다.
APP_JS = """
(function(){
 var root=document.documentElement,btn=document.querySelector('.theme');
 function label(){btn.setAttribute('aria-label',root.dataset.theme==='dark'?'라이트 모드로 바꾸기':'다크 모드로 바꾸기')}
 btn.hidden=false;label();
 btn.addEventListener('click',function(){
  root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';label();
  try{localStorage.setItem('modu-theme',root.dataset.theme)}catch(x){}
 });
 function newer(a,b){
  var x=a.split('.'),y=b.split('.');
  for(var i=0;i<Math.max(x.length,y.length);i++){var d=(parseInt(x[i],10)||0)-(parseInt(y[i],10)||0);if(d)return d>0}
  return false;
 }
 function apply(el,d){
  if(!newer(d.v,el.dataset.ver))return;
  el.dataset.ver=d.v;
  el.querySelector('.ver').textContent='Windows 버전 '+d.v;
  el.querySelector('.btn').href=d.u;
 }
 document.querySelectorAll('[data-repo]').forEach(function(el){
  var repo=el.dataset.repo,key='modu-rel:'+repo;
  try{var c=JSON.parse(sessionStorage.getItem(key));if(c&&Date.now()-c.t<600000){apply(el,c);return}}catch(x){}
  var ctl=new AbortController(),timer=setTimeout(function(){ctl.abort()},6000);
  fetch('https://api.github.com/repos/'+repo+'/releases/latest',{signal:ctl.signal,headers:{Accept:'application/vnd.github+json'}})
  .then(function(r){if(!r.ok)throw 0;return r.json()})
  .then(function(j){
   var exe=(j.assets||[]).filter(function(a){return /\\.exe$/i.test(a.name)});
   var a=exe.filter(function(a){return /-setup-/i.test(a.name)})[0]||exe[0];
   if(!a||!/^https:\\/\\/github\\.com\\//.test(a.browser_download_url))throw 0;
   var d={v:String(j.tag_name).replace(/^v/,''),u:a.browser_download_url,t:Date.now()};
   apply(el,d);try{sessionStorage.setItem(key,JSON.stringify(d))}catch(x){}
  })
  .catch(function(){})
  .finally(function(){clearTimeout(timer)});
 });
})();
"""

TOGGLE = """<button class="theme" type="button" hidden aria-label="테마 바꾸기">
<svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg>
<svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M18.7 5.3l-1.4 1.4M6.7 17.3l-1.4 1.4"/></svg>
</button>"""

DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg>'

WIN_LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true" style="fill:currentColor;stroke:none"><path d="M3 5.5l7.5-1.05v7.050H3zM11.5 4.300L21 3v8.500h-9.500zM3 12.500h7.500v7.050L3 18.500zM11.500 12.500H21V21l-9.500-1.300z"/></svg>'
MAC_LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true" style="fill:currentColor;stroke:none"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>'

FOOT = ("<footer><p>코드 서명이 없어 처음 설치할 때 Windows SmartScreen 경고가 뜰 수 있습니다. "
        "경고 창에서 <span class='nb'>‘추가 정보’를</span> 누른 뒤 <span class='nb'>‘실행’을</span> 누르면 설치됩니다. Mac은 처음 열 때 막히면 <span class='nb'>‘시스템 설정 → 개인정보 보호 및 보안’에서</span> <span class='nb'>‘그래도 열기’를</span> 누르세요. Android는 처음 한 번 <span class='nb'>‘출처를 알 수 없는 앱’</span> 허용이 필요합니다.</p></footer>")


def parts(a):
    return {
        "name": e(a["name"]),
        "desc": e(a["desc"]),
        "icon": lambda size: f'<img class="icon" src="{data_uri(SRC / "icons" / a["icon"], "image/png")}" width="{size}" height="{size}" alt="">',
        "note": f'<span class="note">{e(a["note"])}</span>' if a["note"] else "",
        "btn": f'<a class="btn" href="{e(a["url"])}" aria-label="{e(a["name"])} Windows 설치 파일 다운로드">{WIN_LOGO}Windows 다운로드</a>',
        "apk": (f'<a class="btn apk" href="{e(a["apk_url"])}" aria-label="{e(a["name"])} Android 설치 파일 다운로드">{DL}Android 다운로드</a>'
                f'<span class="meta">Android 버전 {e(a["apk_ver"])}</span>') if a.get("android") else "",
        "mac": (f'<a class="btn mac" href="{e(a["mac_url"])}" aria-label="{e(a["name"])} Mac 앱 다운로드">{MAC_LOGO}Mac 다운로드</a>'
                f'<span class="meta">Mac 버전 {e(a["mac_ver"])} · Apple Silicon</span>') if a.get("mac") else "",
        "ver": f'<span class="ver">Windows 버전 {e(a["ver"])}</span>',
        "gh": f'<a href="https://github.com/{e(a["repo"])}" aria-label="{e(a["name"])} GitHub">GitHub</a>',
        "attr": f'data-repo="{e(a["repo"])}" data-ver="{e(a["ver"])}"',
    }


def ofl_comment():
    text = (SRC / "Pretendard-LICENSE.txt").read_text(encoding="utf-8").replace("-->", "- ->")
    return ("<!--\nEmbedded font \"ModuSans\" is a subset of Pretendard, renamed as required by the license.\n\n"
            + text + "-->")


def page(title, width, css, body, font_css, extra_js=""):
    return f"""<!doctype html>
<html lang="ko">
{ofl_comment() if font_css else ""}
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="icon" href="favicon.ico?v=1" sizes="48x48">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16.png?v=1">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=1">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=1">
<link rel="manifest" href="site.webmanifest?v=1">
<script>{HEAD_JS}</script>
<style>{font_css}{BASE_CSS}:root{{--w:{width}px}}{css}</style>
</head>
<body>
<div class="wrap">
<header><div><h1>모두의 앱</h1><p>Windows·macOS·Android 무료 오픈소스 앱의 최신 설치 파일</p></div>{TOGGLE}</header>
<main>{body}</main>
{FOOT}
</div>
<script>{APP_JS}{extra_js}</script>
</body>
</html>
"""


# B: 앱을 고르면 그 앱 하나를 크게 보여 준다. JS 가 없으면 전부 펼쳐 보인다.
def design():
    css = """
.overview-title{margin:8px 0 14px;font-size:18px;font-weight:700}.pick{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;list-style:none;margin:0 0 24px}.pick a{display:flex;align-items:flex-start;gap:12px;min-height:112px;padding:18px;border:2px solid transparent;border-radius:var(--ad-r-card);background:var(--ad-card);color:var(--ad-text)}.pick a:hover{text-decoration:none;border-color:var(--ad-line)}.pick a[aria-current=true]{border-color:var(--ad-blue)}.pick .icon{flex:none;width:44px;height:44px}.pick strong{display:block;font-size:16px;line-height:1.3}.pick .summary{display:block;color:var(--ad-sub);font-size:13px;line-height:1.45;margin-top:6px}.panel[hidden]{display:none}@media(max-width:700px){.pick{grid-template-columns:1fr;gap:8px}.pick a{min-height:0;padding:14px 16px}.pick .icon{width:40px;height:40px}}
.panels{display:grid;gap:20px}.panel{background:var(--ad-card);border-radius:var(--ad-r-card);padding:36px;scroll-margin-top:20px}.app-head{display:flex;gap:14px;align-items:center}.app-head h2{font-size:22px;font-weight:700}.app-head .desc{font-size:13px}.panel-grid{display:grid;grid-template-columns:1fr 1fr;gap:32px;align-items:center;margin-top:24px}.copy h3{font-size:28px;line-height:1.3;letter-spacing:-.03em}.copy>p{color:var(--ad-sub);font-size:15px;margin:12px 0}.feat{list-style:none;margin:16px 0;display:grid;gap:0;font-size:15px}.feat li{border-bottom:1px solid var(--ad-line);padding:10px 0}.visual{border:1px solid var(--ad-line);border-radius:var(--ad-r-box);overflow:hidden;background:var(--ad-fill)}.visual img{display:block;width:100%;height:auto}.visual figcaption{font-size:12px;color:var(--ad-sub);padding:8px 12px}.downloads{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:20px}.downloads .btn{padding:0 18px;font-size:14px}.download-group{display:flex;flex-direction:column;align-items:flex-start;gap:4px}.download-group .meta{padding-left:4px}.versions{display:flex;flex-wrap:wrap;align-items:center;gap:0 12px;margin-top:8px}.versions .meta{display:inline-flex}.warning{font-size:13px;color:var(--ad-sub);margin-top:10px}.warning a{color:var(--link)}@media(max-width:700px){.intro{padding:36px 0 28px}.panel{padding:24px 20px}.panel-grid{grid-template-columns:1fr;gap:20px}.copy h3{font-size:24px}.downloads .btn{flex:1 1 auto}.visual{max-width:100%}}
"""
    picks = panels = ""
    for a in APPS:
        p = parts(a)
        aid = e(a["id"])
        picks += f'<li><a href="#{aid}" aria-controls="{aid}">{p["icon"](44)}<span><strong>{p["name"]}</strong><span class="summary">{p["desc"]}</span></span></a></li>'
        path = SRC / "visuals" / a["visual"] if a.get("visual") else SRC / "icons" / a["icon"]
        mime = "image/svg+xml" if path.suffix == ".svg" else "image/png"
        caption = a.get("caption", a["name"] + " 아이콘")
        headline = a.get("headline", a["name"])
        caution = '<p class="warning">자동 가림은 빠뜨릴 수 있습니다. 공유 전에 직접 확인해 주세요.</p>' if aid == "capture" else ''
        # Version labels remain adjacent to their corresponding downloads.
        panels += f'''<section class="panel" id="{aid}" aria-label="{p['name']}" {p['attr']}>
<div class="app-head">{p['icon'](52)}<div><h2>{p['name']}</h2><p class="desc">{p['desc']}</p></div></div>
<div class="panel-grid"><div class="copy"><h3>{e(headline)}</h3><p>{e(a['why'])}</p><ul class="feat">{"".join("<li>"+e(x)+"</li>" for x in a['features'])}</ul>{caution}
<div class="downloads"><div class="download-group">{p['btn']}<span class="meta">{p['ver']}</span></div><div class="download-group">{p['mac']}</div><div class="download-group">{p['apk']}</div></div><div class="versions meta">{p['gh']}</div></div>
<figure class="visual"><img src="{data_uri(path,mime)}" alt="{e(caption)}" loading="lazy"><figcaption>{e(caption)}</figcaption></figure></div></section>'''
    body = f'<h2 class="overview-title">앱을 선택해 자세히 살펴보세요</h2><nav aria-label="앱 고르기"><ul class="pick">{picks}</ul></nav><div class="panels">{panels}</div>'
    js = """
(function(){
 var links=[].slice.call(document.querySelectorAll('.pick a'));
 function show(id){
  var valid=links.some(function(a){return a.getAttribute('aria-controls')===id});
  links.forEach(function(a){
   var selected=valid&&a.getAttribute('aria-controls')===id;
   if(selected)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current');
   document.getElementById(a.getAttribute('aria-controls')).hidden=!selected;
  });
 }
 links.forEach(function(a){a.addEventListener('click',function(){show(a.getAttribute('aria-controls'))})});
 addEventListener('hashchange',function(){show(location.hash.slice(1))});
 show(location.hash.slice(1));
})();
"""
    return 1120, css, body, js


def font_face(texts):
    """쓰인 글자만 담은 Pretendard. fontTools 가 없으면 시스템 글꼴을 쓴다."""
    try:
        from fontTools import subset
    except ImportError:
        raise SystemExit("fontTools 없음: .venv 를 확인")
    chars = set("".join(texts)) | {chr(c) for c in range(32, 127)}
    opt = subset.Options(flavor="woff2", layout_features=["*"])
    font = subset.load_font(str(SRC / "PretendardVariable.woff2"), opt)
    s = subset.Subsetter(opt)
    s.populate(text="".join(chars))
    s.subset(font)
    # OFL 의 예약 글꼴 이름: 일부만 담은 수정본은 원래 이름을 쓰지 않는다.
    for rec in font["name"].names:
        if rec.nameID not in (0, 7, 13, 14) and "Pretendard" in rec.toUnicode():
            rec.string = rec.toUnicode().replace("Pretendard", "ModuSans")
    if "CFF " in font:
        raise SystemExit("CFF 글꼴은 내부 이름 변경이 따로 필요함")
    buf = io.BytesIO()
    subset.save_font(font, buf, opt)
    uri = "data:font/woff2;base64," + base64.b64encode(buf.getvalue()).decode()
    return f'@font-face{{font-family:"ModuSans";font-weight:45 920;font-display:swap;src:url("{uri}") format("woff2")}}'


def main():
    width, css, body, js = design()
    face = font_face([Path(__file__).read_text(encoding="utf-8"), (SRC / "apps.json").read_text(encoding="utf-8")])
    (OUT / "index.html").write_text(page("모두의 앱 다운로드", width, css, body, face, js), encoding="utf-8")


if __name__ == "__main__":
    main()
