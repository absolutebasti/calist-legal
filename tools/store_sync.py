#!/usr/bin/env python3
"""Fill the App Store facts on index.html: rating pill, current version, release date and release notes.

Runs daily and on demand from .github/workflows/store.yml. Never type these values into the HTML by hand:
the script owns everything between the <!--store:…--> markers and rewrites it from Apple's public lookup.

Rating rule (same as PowderTrack): show the pill only with at least 5 ratings in the German store and an
average of 4.0 or more; stars below the rounded average are dimmed. No rating count is shown.
"""
import html
import json
import pathlib
import re
import sys
import urllib.request
from datetime import datetime

APP_ID = "6778558156"
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
MONTHS_DE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober",
             "November", "Dezember"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]


def lookup(country):
    url = f"https://itunes.apple.com/lookup?id={APP_ID}&country={country}"
    with urllib.request.urlopen(url, timeout=30) as r:
        results = json.load(r).get("results") or []
    return results[0] if results else None


def paragraphs(text):
    parts = [p.strip() for p in re.split(r"\n\s*\n", text or "") if p.strip()]
    return "".join(f"<p>{html.escape(p).replace(chr(10), '<br>')}</p>" for p in parts)


def star(on):
    cls = "" if on else ' class="off"'
    return f'<svg viewBox="0 0 24 24"{cls}><use href="#star"/></svg>'


def rate_block(de):
    count, avg = de.get("userRatingCount") or 0, de.get("averageUserRating") or 0.0
    hidden = "" if count >= 5 and avg >= 4.0 else " hidden"
    full = round(avg)
    stars = "".join(star(i < full) for i in range(5))
    score_de, score_en = f"{avg:.1f}".replace(".", ","), f"{avg:.1f}"
    return (f'<div class="rate" id="rate"{hidden}><svg class="laurel" viewBox="0 0 16 34" aria-hidden="true">'
            f'<use href="#laurel"/></svg><span class="rate-in"><span class="stars" aria-hidden="true">{stars}</span>'
            f'<span class="score" data-en="{score_en} on the App Store">{score_de} im App Store</span></span>'
            f'<svg class="laurel r" viewBox="0 0 16 34" aria-hidden="true"><use href="#laurel"/></svg></div>')


def news_block(de, en):
    day = datetime.strptime(de["currentVersionReleaseDate"][:10], "%Y-%m-%d")
    date_de = f"{day.day}. {MONTHS_DE[day.month - 1]} {day.year}"
    date_en = f"{day.day} {MONTHS_EN[day.month - 1]} {day.year}"
    version = html.escape(de["version"])
    notes_de = paragraphs(de.get("releaseNotes"))
    notes_en = paragraphs((en or de).get("releaseNotes"))
    return (f'<h2>Version {version}</h2>'
            f'<p class="when" data-en="On the App Store since {date_en}">Seit {date_de} im App Store</p>'
            f'<div class="notes l-de">{notes_de}</div><div class="notes l-en" lang="en">{notes_en}</div>')


def replace(page, name, body):
    pattern = re.compile(rf"(<!--store:{name}-->).*?(<!--/store:{name}-->)", re.S)
    if not pattern.search(page):
        sys.exit(f"marker store:{name} missing in {PAGE.name}")
    return pattern.sub(lambda m: m.group(1) + body + m.group(2), page)


def main():
    de, en = lookup("de"), lookup("us") or lookup("gb")
    if not de:
        sys.exit("App Store lookup returned nothing; leaving the page unchanged")
    page = PAGE.read_text(encoding="utf-8")
    new = replace(page, "rate", rate_block(de))
    new = replace(new, "news", news_block(de, en))
    if new != page:
        PAGE.write_text(new, encoding="utf-8")
        print(f"updated: version {de['version']}, {de.get('userRatingCount')} ratings, avg {de.get('averageUserRating')}")
    else:
        print("unchanged")


if __name__ == "__main__":
    main()
