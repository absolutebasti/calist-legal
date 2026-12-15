# calist-legal

Website and legal documents for the **Calist** app (calisthenics / hybrid training), served by GitHub Pages at
https://calist.torchtechnology.de (repo absolutebasti/calist-legal, CNAME at Hostinger). Bilingual (DE/EN).

## Landing page (`index.html`)

Built after the SlopeTrack landing page: top bar, hero with Kali's Muscle-Up clip, three facts, the four app chapters
(Training, Skills, Community, Progress), the Skill wall, four tiles, "What's new", closing download point and footer.
A download point is on every screen (store badges, QR code and dock on desktop, download bar on phones), and each phone
sees only its own store button.

- **App screens** (`img/app/<de|en>/*.webp`): real Flutter views exported with the app repo's
  `tool/store/export_screens_test.dart` (fictional demo data), placed in Apple's official iPhone bezel and flattened into
  one image. Never a CSS-drawn device. Re-export them when the app changes visibly.
- **Clips** (`video/`): Kali's animations from the app (`assets/video/`), without sound, with a first-frame poster
  (`.webp`) of the same name. They load shortly before they come into view and only visible clips play.
- **App Store facts:** `tools/store_sync.py` writes the rating pill, the current version, its date and the release notes
  between the `<!--store:…-->` markers. The `store` workflow runs it daily and on demand. Never type these by hand.
  The pill shows only with at least 5 ratings and an average of 4.0 or more, without a count.
- **Language:** `?lang=de|en` forces one, then the last choice (`localStorage` key `cl-lang`, shared with the legal
  pages), then the browser. No cookies, no tracking, no third-party requests.
- **Logo:** the original Calist mark on every page: the first app icon's upright volt hexagon ring with an italic C
  inside, left of `CALIST` in Barlow Black Italic, one colour, 28 px. Favicon = that mark on an ink tile
  (`img/favicon.svg`, `img/favicon.png`); the home-screen icon and the large tiles keep today's app icon (Kali).
  Never the "HEX-C" (a hexagon opened and morphed into a C): it was rejected and is not a Calist logo.
- Fonts: Barlow (SIL Open Font License, `fonts/OFL-Barlow.txt`), self-hosted. Headlines are Black Italic like the app.

## Legal and help pages

- **Datenschutzerklärung / Privacy Policy** → [`datenschutz.html`](./datenschutz.html)
- **Nutzungsbedingungen / Terms of Use** → [`nutzungsbedingungen.html`](./nutzungsbedingungen.html)
- **Impressum / Legal Notice** → [`impressum.html`](./impressum.html)
- **Konto löschen / Delete account** → [`konto-loeschen.html`](./konto-loeschen.html)
- **Support** → [`support.html`](./support.html)

The legal addresses are listed in App Store Connect, Google Play and the app itself. Never rename them.

Provider: TORCHTECHNOLOGY LTD · 25 Martiou 27, D. Michael Tower, Flat/Office 105A ·
Egkomi, 2408 Nicosia, Republic of Cyprus · hello@torchtechnology.de

> The legal documents are drafts tailored to the app's actual data processing and reviewed for completeness, but they
> are **not a substitute for review by a qualified lawyer**.
