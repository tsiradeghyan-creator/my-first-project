# Ֆոնտ. Tigran's font folder

RULE (Tigran, 2026-12-28): whenever he says a font, a font pair or a font site is good, or says «պահի», add it here,
newest first in the right section, and push. Read this file before choosing type for anything. The repo is public:
only free-licence font files go in `files/`; for others keep the name and the link.

## Sites
- **Fonts In Use**, https://fontsinuse.com : type a font's name and see real posters, magazines, book covers and packaging made with it,
  instead of an alphabet sample. Use it to check how a font behaves in a real job before choosing it. It is a gallery, not a place to download fonts.
  Saved by Tigran 2026-12-28 from https://www.instagram.com/reel/Dhd0ywDNqxm/ (the reel's example is Helvetica; it says nothing about licences).
- **Google Fonts**, https://fonts.google.com : free. With Armenian (package metadata 6.0.8): Google Sans, Handjet, Noto Sans Armenian, Noto Serif Armenian.
- **fonter.am** : Armenian fonts; check the licence of each one. Tigran's source (2026-12-28). font.am is only a parked domain, no fonts there. Cloud sessions cannot open fonter.am: he downloads and sends the zip.
- Free Armenian fonts on GitHub, seen in search, not tried yet: Gitunik (gagik/gitunik, OFL, Soviet Armenian print), Nin (b4rb13/nin, OFL, Armenian and Latin display serif).

## Latin fonts he chose
- **Michroma** (Google Fonts, OFL, free for paid work): wide, squared-round, calm technical voice, sharp 7. Tigran picked it from 24 for the new agency's logo, 2026-12-28. One weight only, no Armenian: small words under big digits look thin by themselves; pair Armenian text with another font.

## Armenian fonts we have
| Font | Voice | Where | Licence |
|---|---|---|---|
| **Hay Didone** Regular, redrawn by Claude from a picture Tigran sent | elegant, high contrast, very thin hairlines; headlines and covers, not small text; Armenian and digits, no Latin | sent in chat 2027-01-02 as HayDidone.zip; not in this repo | author of the original typeface unknown: clear the rights before paid use |
| **GAA Gayane** (12 cuts, Regular to ExtraBold, italics), by Gayane Andreasyan | soft poster face; Armenian, Latin and digits drawn by one hand | sent by Tigran 2026-12-28 as a zip from fonter.am; the files stay with him, not in this repo | «All rights reserved» in the file: ask the author or fonter.am before paid use |
| Noto Serif Armenian, ExtraCondensed Black | cinema headline, strong contrast | `files/SerifXC.ttf` | OFL, free for paid work |
| Noto Serif Armenian, ExtraCondensed ExtraLight | elegant, melodrama, second line under a black headline | `files/SerifXCThin.ttf` | OFL |
| Noto Serif Armenian, Black | historical, monumental | `files/SerifBlack.ttf` | OFL |
| Noto Sans Armenian, ExtraCondensed Black | comedy, family, loud | `files/SansXC.ttf` | OFL |
| Handjet Bold | pixel, AI, technology | `files/Pix.ttf` | OFL |
| Montserratarm, all weights | small text, labels, children's titles in Black | `../reels/engines/fonts/` | OFL |
| Bebas-Arm | tall capitals; no real lowercase | `../reels/engines/fonts/` | not written in the file, check before a paid job |
| GHEA Mariam | book text | reel-bots skill fonts | Armenian National Book Chamber, ask before selling a book |
| FreeMono | script page, typewriter | director-desk skill fonts | GNU FreeFont |

The files in `files/` are fixed cuts taken from the Google Fonts variable fonts with fonttools (width 62.5, weights 900 / 250).

## Pairs
- **Wide squared lowercase for a logo line** (Eurostile / Microgramma Extended look, from a mockup he sent 2026-12-29: «էս էլ եմ հավանում, նոր ֆոնտը»). The exact font in the mockup is not identified. Free match we use: Michroma in lowercase, OFL.
- **Michroma (short Latin labels, capitals only) + Montserratarm Bold / Regular / SemiBold (all Armenian)**: the new agency's brand book, 2026-12-28, waiting for Tigran's verdict. Both OFL.
- **GAA Gayane ExtraBold for giant words and numbers + Regular for the second line + SemiBold for small labels** (logo film v5). One family for everything; never stretch it, change the size.
- Headline SerifXC + second line SerifXCThin + labels Montserratarm SemiBold (logo film v3, waiting for Tigran's verdict).
- Bebas-Arm + Montserratarm: Maghakian posts, in use.
- Never two look-alikes together. More rules, brand fonts and sources: `../memory/design-references.md`, «Which font goes with which».
