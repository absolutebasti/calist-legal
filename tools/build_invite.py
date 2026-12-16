#!/usr/bin/env python3
"""Writes the friend invitation pages: /invite/ (English) and /<lang>/invite/.

The app shares https://calist.torchtechnology.de/{lang}/invite/?code=<12 hex>
(English without the language prefix). With the app installed, iOS opens the
app directly through .well-known/apple-app-site-association; the page is what
everyone else sees: the code, an "Open in Calist" button, the store badges and
how to enter the code by hand.

Edit the strings here, then run:  python3 tools/build_invite.py
Never edit the generated index.html files by hand.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://calist.torchtechnology.de"
APP_STORE = "https://apps.apple.com/app/id6778558156"
PLAY = "https://play.google.com/store/apps/details?id=de.calist.calist"

# Same wording as the app's share message (leagueInviteMessage, Community tab
# and Friends labels in lib/l10n/app_*.arb), so the link and the app agree.
T = {
    "en": dict(
        title="Join me on Calist",
        lead="You have been invited to Calist. The friend code connects you both in the app.",
        code="Friend code", open="Open in Calist", copy="Copy code", copied="Code copied",
        noapp="Don’t have the app yet?",
        s1="Download Calist from the App Store or Google Play.",
        s2="Then open this link again, or paste the code under Community → Friends.",
        bad="This link has no valid code. Ask your friend for a new invitation.",
        desc="Calisthenics training with skills, strength and community. Open the invitation and connect with the friend code.",
        legal=("Imprint", "Privacy", "Support"),
    ),
    "de": dict(
        title="Trainiere mit mir auf Calist",
        lead="Du wurdest zu Calist eingeladen. Mit dem Freundescode verbindet ihr euch in der App.",
        code="Freundescode", open="In Calist öffnen", copy="Code kopieren", copied="Code kopiert",
        noapp="Noch keine App?",
        s1="Lade Calist im App Store oder bei Google Play.",
        s2="Öffne danach diesen Link noch einmal oder füge den Code unter Community → Freunde ein.",
        bad="Dieser Link enthält keinen gültigen Code. Bitte um eine neue Einladung.",
        desc="Calisthenics-Training mit Skills, Kraft und Community. Öffne die Einladung und verbinde dich mit dem Freundescode.",
        legal=("Impressum", "Datenschutz", "Support"),
    ),
    "fr": dict(
        title="Rejoins-moi sur Calist",
        lead="Voici ton invitation à Calist. Le code ami vous relie tous les deux dans l’app.",
        code="Code ami", open="Ouvrir dans Calist", copy="Copier le code", copied="Code copié",
        noapp="Pas encore l’app ?",
        s1="Télécharge Calist sur l’App Store ou Google Play.",
        s2="Ouvre ensuite ce lien à nouveau ou colle le code dans Communauté → Amis.",
        bad="Ce lien ne contient pas de code valide. Demande une nouvelle invitation.",
        desc="Entraînement calisthenics avec skills, force et communauté. Ouvre l’invitation et connecte-toi avec le code ami.",
    ),
    "it": dict(
        title="Allenati con me su Calist",
        lead="Ecco il tuo invito a Calist. Il codice amico vi collega nell’app.",
        code="Codice amico", open="Apri in Calist", copy="Copia codice", copied="Codice copiato",
        noapp="Non hai ancora l’app?",
        s1="Scarica Calist dall’App Store o da Google Play.",
        s2="Poi apri di nuovo questo link oppure incolla il codice in Community → Amici.",
        bad="Questo link non contiene un codice valido. Chiedi un nuovo invito.",
        desc="Allenamento calisthenics con skill, forza e community. Apri l’invito e collegati con il codice amico.",
    ),
    "es": dict(
        title="Entrena conmigo en Calist",
        lead="Aquí tienes tu invitación a Calist. El código de amigo os conecta en la app.",
        code="Código de amigo", open="Abrir en Calist", copy="Copiar código", copied="Código copiado",
        noapp="¿Aún no tienes la app?",
        s1="Descarga Calist en el App Store o en Google Play.",
        s2="Después abre este enlace de nuevo o pega el código en Comunidad → Amigos.",
        bad="Este enlace no contiene un código válido. Pide una nueva invitación.",
        desc="Entrenamiento de calistenia con skills, fuerza y comunidad. Abre la invitación y conéctate con el código de amigo.",
    ),
    "pl": dict(
        title="Trenuj ze mną w Calist",
        lead="Oto twoje zaproszenie do Calist. Kod znajomego połączy was w aplikacji.",
        code="Kod znajomego", open="Otwórz w Calist", copy="Kopiuj kod", copied="Kod skopiowany",
        noapp="Nie masz jeszcze aplikacji?",
        s1="Pobierz Calist z App Store lub Google Play.",
        s2="Potem otwórz ten link ponownie albo wklej kod w Społeczność → Znajomi.",
        bad="Ten link nie zawiera prawidłowego kodu. Poproś o nowe zaproszenie.",
        desc="Trening kalisteniki z umiejętnościami, siłą i społecznością. Otwórz zaproszenie i połącz się kodem znajomego.",
    ),
    "pt": dict(
        title="Treina comigo no Calist",
        lead="Aqui está o teu convite para o Calist. O código de amigo liga-vos na app.",
        code="Código de amigo", open="Abrir no Calist", copy="Copiar código", copied="Código copiado",
        noapp="Ainda não tens a app?",
        s1="Descarrega o Calist na App Store ou no Google Play.",
        s2="Depois abre este link novamente ou cola o código em Comunidade → Amigos.",
        bad="Este link não contém um código válido. Pede um novo convite.",
        desc="Treino de calistenia com skills, força e comunidade. Abre o convite e liga-te com o código de amigo.",
    ),
    "nl": dict(
        title="Train met mij op Calist",
        lead="Hier is je uitnodiging voor Calist. De vriendencode verbindt jullie in de app.",
        code="Vriendencode", open="Openen in Calist", copy="Code kopiëren", copied="Code gekopieerd",
        noapp="Heb je de app nog niet?",
        s1="Download Calist in de App Store of via Google Play.",
        s2="Open daarna deze link opnieuw of plak de code onder Community → Vrienden.",
        bad="Deze link bevat geen geldige code. Vraag om een nieuwe uitnodiging.",
        desc="Calisthenics-training met skills, kracht en community. Open de uitnodiging en maak verbinding met de vriendencode.",
    ),
    "tr": dict(
        title="Calist’te birlikte antrenman yapalım",
        lead="Calist davetin burada. Arkadaş kodu sizi uygulamada birbirinize bağlar.",
        code="Arkadaş kodu", open="Calist’te aç", copy="Kodu kopyala", copied="Kod kopyalandı",
        noapp="Uygulama henüz sende yok mu?",
        s1="Calist’i App Store’dan veya Google Play’den indir.",
        s2="Ardından bu bağlantıyı yeniden aç ya da kodu Topluluk → Arkadaşlar bölümüne yapıştır.",
        bad="Bu bağlantıda geçerli bir kod yok. Yeni bir davet iste.",
        desc="Beceri, güç ve topluluk ile kalistenik antrenmanı. Daveti aç ve arkadaş koduyla bağlan.",
    ),
}

# The legal pages exist in German and English; every other language gets the
# English labels and the English view of those pages.
def brand() -> str:
    """The header logo, copied from the legal pages so it never drifts."""
    html = (ROOT / "support.html").read_text(encoding="utf-8")
    start = html.index('<a class="brand"')
    return html[start:html.index("</a>", start) + len("</a>")]


def page(lang: str, d: dict, logo: str) -> str:
    e = {k: escape(v) if isinstance(v, str) else v for k, v in d.items()}
    path = "/invite/" if lang == "en" else f"/{lang}/invite/"
    legal = d.get("legal", T["en"]["legal"])
    q = "" if lang == "de" else "?lang=en"
    badge = "de" if lang == "de" else "en"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0B0D10">
<meta name="robots" content="noindex">
<title>{e['title']} · Calist</title>
<meta name="description" content="{e['desc']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Calist">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:title" content="{e['title']}">
<meta property="og:description" content="{e['desc']}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6778558156">
<link rel="icon" href="/img/favicon.png" sizes="64x64" type="image/png">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/Barlow-BlackItalic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<style>
.invite{{max-width:520px;text-align:center;padding-top:8vh}}
.invite h1{{font:italic 900 clamp(34px,9vw,54px)/1.05 Barlow,-apple-system,sans-serif;margin:0 0 14px;color:var(--paper)}}
.invite .lead{{color:var(--muted);margin:0 auto 28px;max-width:30em}}
.card{{background:var(--raised);border:1px solid var(--line);border-radius:22px;padding:22px 20px 24px;margin:0 0 30px}}
.card .label{{display:block;color:var(--muted);font-size:14px;letter-spacing:.04em;text-transform:uppercase}}
.card .code{{display:block;white-space:nowrap;font:italic 900 clamp(26px,8vw,44px)/1.2 Barlow,-apple-system,sans-serif;letter-spacing:.04em;color:var(--volt);margin:6px 0 18px;word-spacing:.15em}}
.card .btns{{display:flex;flex-direction:column;gap:12px}}
.card button.btn{{font:inherit;font-weight:600;cursor:pointer;background:none}}
.steps{{text-align:left;margin:0 auto;max-width:28em}}
.steps h2{{font-size:18px;color:var(--paper);margin:0 0 10px;text-align:center}}
.steps ol{{margin:0 0 22px;padding-left:1.3em;color:var(--text)}}
.badges{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}}
.badges img{{display:block;height:52px;width:auto}}
.bad{{display:none}}
.nocode .card,.nocode .lead{{display:none}}.nocode .bad{{display:block;color:var(--paper);margin:0 0 28px}}
[data-dev=android] .open{{display:none}}
[data-dev=ios] .badges a[href*="play.google.com"],[data-dev=android] .badges a[href*="apps.apple.com"]{{display:none}}
</style>
</head>
<body>
<header class="top">
{logo}
</header>
<main class="invite">
<h1>{e['title']}</h1>
<p class="lead">{e['lead']}</p>
<p class="bad">{e['bad']}</p>
<div class="card">
<span class="label">{e['code']}</span>
<span class="code" id="code">············</span>
<div class="btns">
<a class="btn primary open" id="open" href="calist://invite/">{e['open']}</a>
<button class="btn secondary" type="button" id="copy" data-done="{e['copied']}">{e['copy']}</button>
</div>
</div>
<section class="steps">
<h2>{e['noapp']}</h2>
<ol><li>{e['s1']}</li><li>{e['s2']}</li></ol>
<div class="badges"><a class="badge" href="{APP_STORE}"><img src="/img/app-store-{badge}.svg" alt="App Store" width="156" height="52"></a><a class="badge" href="{PLAY}"><img src="/img/google-play-{badge}.png" alt="Google Play" width="175" height="52"></a></div>
</section>
</main>
<footer>
<nav aria-label="{escape(legal[0])}"><a href="/impressum.html{q}">{escape(legal[0])}</a><a href="/datenschutz.html{q}">{escape(legal[1])}</a><a href="/support.html{q}">{escape(legal[2])}</a></nav>
<p>© 2026 TORCHTECHNOLOGY LTD</p>
</footer>
<script>
(function(){{
  var ua=navigator.userAgent,root=document.documentElement;
  root.dataset.dev=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1)?'ios':/Android/.test(ua)?'android':'other';
  var all=new URLSearchParams(location.search).getAll('code');
  var code=all.length===1&&/^[A-Fa-f0-9]{{12}}$/.test(all[0])?all[0].toUpperCase():null;
  if(!code){{document.body.classList.add('nocode');return;}}
  document.getElementById('code').textContent=code.replace(/(.{{4}})(?=.)/g,'$1 ');
  document.getElementById('open').href='calist://invite/'+code;
  var copy=document.getElementById('copy');
  copy.addEventListener('click',function(){{
    var done=function(){{copy.textContent=copy.dataset.done;}};
    if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(code).then(done,function(){{}});}}
  }});
}})();
</script>
</body>
</html>
"""


def main() -> None:
    logo = brand()
    for lang, d in T.items():
        out = ROOT / ("invite" if lang == "en" else f"{lang}/invite") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, d, logo), encoding="utf-8")
        print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
