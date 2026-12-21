"""Click-to-load YouTube player for the site's videos (PR #93, 2026-12-21).

Every <video src="X.mp4"></video> whose file has the same video, in the same language, on the Thorcast AI YouTube
channel (tools/youtube_ids.json) becomes a cover with a play button; the click opens youtube-nocookie.com enlarged in
a modal. Nothing loads from YouTube before the click. Case and tutorial covers are framed on the card so the series
number (01, 03...) does not show. Videos without a YouTube version stay as .mp4.

The page builders call apply() on what they write. Run `python3 tools/yt_lite.py` from the repo root to apply it to
every page (idempotent)."""
import glob
import json
import os
import re

IDS = json.load(open(os.path.join(os.path.dirname(__file__), "youtube_ids.json"), encoding="utf-8"))
PLAY = {"es": "Reproducir", "en": "Play", "pt": "Reproduzir"}
CSS = '<style id="yt-lite-css">.yt-lite{position:relative;display:block;width:100%;aspect-ratio:16/9;cursor:pointer;overflow:hidden}.yt-lite .yt-lite-play{position:absolute;inset:0;width:100%;height:100%;border:0;background:transparent;cursor:pointer}.yt-lite .yt-lite-play::before{content:"";position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:12px;background:rgba(10,15,26,.82);box-shadow:0 4px 18px rgba(0,0,0,.45);transition:background .15s}.yt-lite .yt-lite-play::after{content:"";position:absolute;left:50%;top:50%;margin:-10px 0 0 -6px;border-style:solid;border-width:10px 0 10px 17px;border-color:transparent transparent transparent #fff}.yt-lite:hover .yt-lite-play::before,.yt-lite .yt-lite-play:focus-visible::before{background:#e5484d}.yt-modal{position:fixed;inset:0;z-index:10000;display:flex;align-items:center;justify-content:center;padding:24px;background:rgba(5,8,15,.9)}.yt-modal-box{position:relative;width:min(1200px,92vw,calc((100vh - 120px)*16/9));aspect-ratio:16/9;background:#000;border-radius:12px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.6)}.yt-modal-box iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.yt-modal-close{position:absolute;top:16px;right:20px;width:44px;height:44px;border:0;border-radius:50%;background:rgba(255,255,255,.12);color:#fff;font-size:28px;line-height:44px;cursor:pointer}.yt-modal-close:hover,.yt-modal-close:focus-visible{background:rgba(255,255,255,.25)}</style>'
JS = '<script id="yt-lite-js">(function(){var m,last,lab={es:"Cerrar video",pt:"Fechar vídeo",en:"Close video"}[(document.documentElement.lang||"en").slice(0,2)]||"Close video";function close(){if(!m)return;m.remove();m=null;document.removeEventListener("keydown",key);document.body.style.overflow="";if(last)last.focus()}function key(e){if(e.key==="Escape")close()}document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".yt-lite");if(!b)return;e.preventDefault();last=b.querySelector("button");m=document.createElement("div");m.className="yt-modal";m.setAttribute("role","dialog");m.setAttribute("aria-modal","true");m.setAttribute("aria-label",b.getAttribute("data-title")||"");var x=document.createElement("button");x.type="button";x.className="yt-modal-close";x.setAttribute("aria-label",lab);x.textContent="\\u00d7";var box=document.createElement("div");box.className="yt-modal-box";var f=document.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+b.getAttribute("data-yt")+"?autoplay=1&rel=0&playsinline=1";f.title=b.getAttribute("data-title")||"";f.allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";f.allowFullscreen=true;f.referrerPolicy="strict-origin-when-cross-origin";box.appendChild(f);m.appendChild(x);m.appendChild(box);m.addEventListener("click",function(ev){if(ev.target===m||ev.target===x)close()});document.body.appendChild(m);document.body.style.overflow="hidden";document.addEventListener("keydown",key);x.focus()})})();</script>'
_VIDEO = re.compile(r"<video ([^>]*)></video>")


def _attr(a, n):
    m = re.search(n + r'="([^"]*)"', a)
    return m.group(1) if m else None


def apply(s):
    lang = (re.search(r'<html[^>]*lang="(\w+)', s) or [None, "en"])[1][:2]

    def rep(m):
        a = m.group(1)
        vid = IDS.get(_attr(a, "src"))
        if not vid:
            return m.group(0)
        label, poster, st = _attr(a, "aria-label") or "", _attr(a, "poster") or "", _attr(a, "style")
        if st:
            st = st.replace(";background:#000", "").replace("background:#000;", "").replace("background:#000", "")
        fit = "83.3% 65.2%/133.4% auto" if poster.startswith(("assets/use-cases/", "assets/tutorials/")) else "center/contain"
        style = (st + ";" if st else "") + f"background:#000 url('{poster}') {fit} no-repeat"
        return (f'<div class="yt-lite" data-yt="{vid}" data-title="{label}" style="{style}">'
                f'<button type="button" class="yt-lite-play" aria-label="{PLAY.get(lang, "Play")}: {label}"></button>'
                f'<noscript><a href="https://www.youtube.com/watch?v={vid}">{label}</a></noscript></div>')

    s = _VIDEO.sub(rep, s)
    if 'class="yt-lite"' in s:
        if 'id="yt-lite-css"' not in s:
            s = s.replace("</head>", CSS + "</head>", 1)
        if 'id="yt-lite-js"' not in s:
            s = s.replace("</body>", JS + "</body>", 1)
    return s


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob("*.html")):
        s = open(f, encoding="utf-8").read()
        t = apply(s)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
            n += 1
            print("yt-lite:", f)
    print(n, "pages changed")
