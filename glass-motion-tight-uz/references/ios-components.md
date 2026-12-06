# iOS components: bundled specs

Every size is iOS points x k (k = 2.66 for a 1080px-wide reel). Classes live in
`assets/base.css`; the worked example (`examples/claude-reel/beats.html`) shows each
one in use with its animation. Use these when Figma isn't connected or its call limit
is used up. With Figma, the kit node ids in SKILL.md are the source of truth.

## Kit-derived values

| Component (kit node) | Class | Key values at k = 2.66 |
|---|---|---|
| Notification, Default (`1259:11286`, pulled from Figma) | `.kit-notification` inside `.morph-shell` | 370pt -> 984px wide, radius 23pt -> 61px, padding 14/18/14/14pt -> 37/48/37/37px, icon 38pt -> 101px radius 27px, gap 10pt -> 27px. Title SF Pro Text Semibold 16/20pt (43/53px, tracking -0.9pt -> -2.4px); body Footnote 13/18pt (35/48px, -0.2px); time Footnote, right 4pt. Kit material `rgba(245,245,245,.4)` + blur 40 disappears on white: use the light material on white, the dark material on footage |
| Toggle (`10:2583` on / `10:2586` off) | `.toggle` > `.on` + `.knob` | track 51x31pt -> 136x82px capsule, off `#E9E9EA`, on green; knob 27pt -> 72px white, inset 2pt -> 5px, shadow `0 3px 8px rgba(0,0,0,.15), 0 3px 1px rgba(0,0,0,.06)`. Animate: knob x 0 -> 59px on SNAPPY, width 72 -> 84 -> 72 mid-slide, `.on` opacity 0 -> 1 |
| Table View rows (`1033:8170`) | `.group` > `.row`, `.ghead`, `.sepl` | inset grouped, fill `#F2F2F7`, radius 10pt -> 27px; row 130px tall, padding 16pt -> 43px; icon tile 29pt -> 77px radius 7pt -> 19px; label Body 17pt -> 45px; header Footnote caps `rgba(60,60,67,.6)`; separator inset to the label (152px), 0.6px |
| Buttons, Filled (`839:9700`) | `.getBtn` | capsule, 84px tall, blue `#007AFF`, white 15pt semibold -> 40px. Press = scale .96 for 70ms then SNAPPY back. Morph to a progress ring by shrinking width to 84 and fading text + fill |
| Progress ring | `.ring` (SVG circle r 36, stroke 8, dasharray 226.2) | tween `stroke-dashoffset` 226.2 -> 0 |
| Text Field, Typing (`211:5757`) | `.tfield` (light), `.composer-dark` (dark), `.comment-field` (capsule) | 36pt tall -> 96px, fill `rgba(118,118,128,.12)` (light) or dark material, radius 10pt -> 27px or capsule; placeholder `rgba(60,60,67,.3)`; caret 4x48px accent; `typeInto()` types at 18 chars/s |
| Send button | `.sendBtn` | 84px circle, accent fill, Lucide `arrow-up` 48px. Pops in on SNAPPY (scale 0 -> 1) when typing starts |
| Messages, sender (`802:6616`) | `.bubble-light`, `.bubble-dark` | blue `#007AFF` (light) / `#0A84FF` (dark), white 17pt -> 44-46px, radius 18pt -> 48px, height ~104px. Rises from the field on SMOOTH; "Delivered/Commented" Footnote fades in under it |
| Sheets, floating (`1151:9513`) | `.kit-sheet` + `.sheet-title`, `.sheet-sub`, `.step` | white, radius 64px, grabber 36x5pt -> 96x13px; grows its height on SMOOTH as rows are added; step rows 250px with 96px number circle that crossfades to a green check |
| Live Activity / Dynamic Island (`403:6478`) | `.island` > `.island-open`, `.island-pill` | black `#000`; closed capsule 420x116px; opens on MORPH to 984x600 radius 90; tasks 96px rows with 64px icon -> green check; bar 20px; folds to a 760x160 pill. Dark colors inside |
| Kit/widget-pack card | `.morph-shell` + `.io-widget` | 984x560 white, radius 60, card shadow + 1px rim; header 64px tile + Footnote-bold label; rows with 120px tiles, Title 3 46px, Footnote meta |
| Status pill (dark) | `.status-pill` | 100px capsule dark material; spinner 60px -> green check |
| App row | `.app-row` | 984x230 white card radius 60, 150px gradient tile radius 38, Title 58px bold, subtitle 38px secondary |

## Materials

- Light (glass on white): `rgba(242,242,247,.86)`, `backdrop-filter: blur(30px) saturate(180%)`, 1px rim `rgba(0,0,0,.06)`, shadow `0 2px 6px rgba(0,0,0,.05), 0 18px 50px rgba(0,0,0,.10)`.
- Dark (glass on footage, `.dmat`): `rgba(28,28,30,.55)`, `blur(30px) saturate(160%)`, `inset 0 1px 0 rgba(255,255,255,.12)`, `0 0 0 1px rgba(255,255,255,.14)`, `0 18px 50px rgba(0,0,0,.25)`.
- White card on white: `0 1px 2px rgba(0,0,0,.04), 0 12px 40px rgba(0,0,0,.08)` + 1px `rgba(0,0,0,.05)` rim.

## Type scale (Inter stands in for SF Pro)

| iOS style | pt | px at k |
|---|---|---|
| Large Title | 34 bold | 90 (free titles up to 102) |
| Title 2 | 22 bold | 58 |
| Title 3 / row title | 17-20 semibold | 45-53 |
| Body | 17 / 22 lh, -0.408 | 45 / 58 |
| Subheadline | 15 | 40 |
| Footnote | 13 / 18 lh, -0.078 | 35 / 48 |
| Captions (reel) | n/a | 62 bold, -1.5 tracking |

## Not prebuilt (build from the kit or these numbers)

- Alert (`9:1330`): 270pt -> 718px wide, radius 14pt -> 37px, title 17pt semibold, body 13pt, buttons 44pt -> 117px with hairline separators; page veil `rgba(0,0,0,.20)` over the white page only.
- Segmented picker (`7:911`): 32pt -> 85px tall, track `rgba(118,118,128,.12)` radius 9pt -> 24px, selected pill white radius 7pt -> 19px with `0 3px 8px rgba(0,0,0,.12)`.
- Slider (`10:5488`): track 4pt -> 11px, thumb 28pt -> 74px white with toggle-knob shadow.
- Contextual menu (`23:1300`): 250pt -> 665px wide, radius 13pt -> 35px, rows 44pt -> 117px, light material.
