# calist-legal

Website and legal documents for the **Calist** app (calisthenics / hybrid training), served by GitHub Pages at
https://calist.torchtechnology.de (repo absolutebasti/calist-legal, CNAME at Hostinger). Bilingual (DE/EN).

## Landing page (`index.html`)

Built after the PowderTrack landing page: top bar, hero with Kali's Muscle-Up clip, three facts, the four app chapters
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

Same pages and footer as every app of the Torch family (reference: PowderTrack, https://powdertrack.torchtechnology.de):

| Page | Address (canonical, listed in the stores and the app) | Family path (forwards, `noindex`) |
|---|---|---|
| Datenschutzerklärung / Privacy policy | [`datenschutz.html`](./datenschutz.html) | `privacy.html` |
| Nutzungsbedingungen / Terms of use | [`nutzungsbedingungen.html`](./nutzungsbedingungen.html) | `terms.html` |
| Impressum / Legal notice | [`impressum.html`](./impressum.html) | `imprint.html` |
| Konto löschen / Delete account (Google Play's web link) | [`konto-loeschen.html`](./konto-loeschen.html) | `delete-account.html` |
| Support | [`support.html`](./support.html) | – |
| Not found | [`404.html`](./404.html) | – |

The German addresses are listed in App Store Connect, Google Play and the app itself (`lib/core/config/backend.dart`).
Never rename them; the English family paths only forward to them (query and hash kept).

- **One frame for all of them:** `style.css` (app tokens, Barlow logo) and `lang.js` (language: `?lang=` → last choice
  `cl-lang` → browser; the button shows the current language). Top bar: logo, Support · Datenschutz · Nutzung ·
  Impressum, language. Footer: Impressum · Datenschutz · Nutzungsbedingungen · Support · Konto löschen, © line,
  language. The landing page has the same footer order and language menu.
- **Legal notice:** the Cyprus canon, word for word the PowderTrack text
  (https://powdertrack.torchtechnology.de/imprint.html) with the app name swapped. Never § 5 DDG or § 18 MStV. Copy
  company data from there, never type it.
- **German is binding, English beside it.** Change both language blocks together and update the "Stand" line at the
  top and at the end.
- `robots.txt` and `sitemap.xml` list the indexable pages; `404.html` and the forwarding pages stay out.

## Friend invitations (`/invite/`, `/<lang>/invite/`)

The app shares `https://calist.torchtechnology.de/{lang}/invite/?code=<12 hex>` (English without the language
prefix; languages de, fr, it, es, pl, pt, nl, tr). With the app installed, iOS opens the app straight away through
`.well-known/apple-app-site-association` (team `YPWP5W574Q`, bundle `de.calist.calist`). Everyone else sees the page:
the code, "Open in Calist" (`calist://invite/<CODE>`, hidden on Android, which has no link handler), "Copy code",
the store badge for the device, and how to enter the code under Community → Friends.

- The ten pages are generated: edit the strings in `tools/build_invite.py`, then run `python3 tools/build_invite.py`.
  Never edit `invite/index.html` or `<lang>/invite/index.html` by hand.
- The wording follows the app's share message and tab labels (`leagueInviteMessage`, `communityTab`,
  `leagueFriends` in the app's `lib/l10n/app_*.arb`). The pages are `noindex`; the code never leaves the browser.
- The path shape is a contract with the app (`lib/data/community/community_invite_links.dart` and
  `ios/Runner/AppDelegate.swift`): changing it here breaks every link already shared.

Provider: TORCHTECHNOLOGY LTD · 25 Martiou 27, D. Michael Tower, Flat/Office 105A ·
Egkomi, 2408 Nicosia, Republic of Cyprus · hello@torchtechnology.de

> The legal documents are drafts tailored to the app's actual data processing and reviewed for completeness, but they
> are **not a substitute for review by a qualified lawyer**.
