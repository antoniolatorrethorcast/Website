"""YouTube videos on the pages with the most Search Console impressions (2026-12-21).

Each page gets one video from the Thorcast AI channel in its own language, before its second section, with the
click-to-load player of tools/yt_lite.py and a VideoObject in the page's JSON-LD. English has no credit scoring video
yet, so English pages show «What is Thorcast?». build_compare_faq.page() calls add() for every page it writes."""
import html

BASE = "https://thorcast.ai/"

# key: (YouTube id, title, upload date, ISO duration or "", cover, cropped cover?)
V = {
    "intro-en": ("LUn8zrkCpIo", "What is Thorcast? AI predictive models in minutes, not months", "2026-11-26", "PT1M22S", "assets/videos/thumbs/intro-en.jpg", False),
    "intro-pt": ("1W-mwx-krtQ", "O que é a Thorcast? Modelos preditivos com IA em minutos, não em meses", "2026-11-26", "PT1M27S", "assets/videos/thumbs/intro-pt.jpg", False),
    "how-es": ("DqfBr4gjvQI", "Cómo crear un modelo predictivo con IA: Thorcast.AI en 1 minuto", "2026-11-25", "PT1M6S", "assets/videos/thumbs/how.jpg", False),
    "t3-es": ("thJt8Sv9Ob4", "Cómo entrenar un modelo de machine learning con datos enriquecidos (tutorial)", "2026-11-25", "PT3M39S", "assets/videos/thumbs/t3.jpg", False),
    "mjo-es": ("10EYUrX_BoY", "AutoML con un agente de IA: MJÖ construye su modelo predictivo", "2026-11-25", "PT3M40S", "assets/videos/thumbs/mjo.jpg", False),
    "b1-es": ("SI-sySaMi_Q", "Scoring crediticio con IA: aprobar más créditos con el mismo riesgo", "2026-11-20", "PT1M1S", "assets/use-cases/banking/01-originacion-credito-cover.webp", True),
    "c5-es": ("N4eNAYgbA8g", "Customer Lifetime Value (CLTV) con IA: dónde invertir para captar", "2026-11-23", "", "assets/use-cases/insurance-brokers/05-valor-cliente-cover.webp", True),
}

PAGES = {
    # English: the five pages with the most impressions, plus CLTV and cutoff optimization
    "how-to-choose-credit-scoring-software.html": "intro-en",
    "alternative-data-credit-scoring.html": "intro-en",
    "predictive-analytics-platform-alternatives.html": "intro-en",
    "bad-rate.html": "intro-en",
    "thorcast-vs-datarobot.html": "intro-en",
    "customer-lifetime-value-cltv.html": "intro-en",
    "credit-cutoff-optimization.html": "intro-en",
    # Spanish versions of the same topics
    "como-elegir-software-scoring-crediticio.html": "how-es",
    "datos-alternativos-scoring-crediticio.html": "t3-es",
    "alternativas-plataformas-analitica-predictiva.html": "mjo-es",
    "tasa-de-malos-bad-rate.html": "b1-es",
    "thorcast-vs-datarobot-es.html": "mjo-es",
    "valor-de-vida-del-cliente-cltv.html": "c5-es",
    "optimizacion-punto-de-corte-credito.html": "b1-es",
    # Portuguese versions that exist
    "como-escolher-software-de-credit-scoring.html": "intro-pt",
    "alternativas-plataformas-analise-preditiva.html": "intro-pt",
    "thorcast-vs-datarobot-pt.html": "intro-pt",
}

_PLAY = {"en": "Play", "es": "Reproducir", "pt": "Reproduzir"}
_LEAD = {"en": "Video", "es": "Video", "pt": "Vídeo"}


def _dur(iso):
    if not iso:
        return ""
    m, s = iso[2:].rstrip("S").split("M")
    return f" · {int(m)}:{int(s):02d}"


def add(fname, lang, body, ld_main):
    """Return (body, ld_main) with the page's video, or both unchanged."""
    key = PAGES.get(fname)
    if not key or 'class="yt-lite"' in body:
        return body, ld_main
    vid, title, date, dur, cover, crop = V[key]
    t = html.escape(title)
    fit = "83.3% 65.2%/133.4% auto" if crop else "center/cover"
    block = (f'<figure style="margin:8px 0 36px"><div class="yt-lite" data-yt="{vid}" data-title="{t}" '
             f"style=\"width:100%;border-radius:14px;border:1px solid var(--border-dark);background:#000 url('{cover}') {fit} no-repeat\">"
             f'<button type="button" class="yt-lite-play" aria-label="{_PLAY[lang]}: {t}"></button>'
             f'<noscript><a href="https://www.youtube.com/watch?v={vid}">{t}</a></noscript></div>'
             f'<figcaption style="font-size:13px;color:var(--text-gray);margin-top:10px">{_LEAD[lang]}: {t}{_dur(dur)}</figcaption></figure>')
    # before the second section heading, so the reader meets it after the opening section
    i = body.find("<h2", body.find("<h2") + 1)
    if i < 0:
        i = body.find("<h2")
    body = body[:i] + block + body[i:] if i >= 0 else body + block
    vo = {"@type": "VideoObject", "name": title, "description": title, "thumbnailUrl": BASE + cover, "uploadDate": date + "T09:00:00-03:00",
          "embedUrl": f"https://www.youtube.com/embed/{vid}", "url": f"https://www.youtube.com/watch?v={vid}"}
    if dur:
        vo["duration"] = dur
    ld = list(ld_main) if isinstance(ld_main, list) else [ld_main]
    return body, ld + [vo]
