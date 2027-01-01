# Changelog

## 2026-11-06

- First version: data to 6 Nov 2026, ten tests plus source cross-reference.

## 2026-11-09

- Removed the Rosstat leak section and all leak figures until the raw data is available.
- Removed The Economist casualty model in all forms (8 estimates, card and echo-chamber text). Replaced the Mediazona named count sourced via an Economist article with Mediazona's own 6 Nov figure; dropped an extrapolation found only there.

## 2026-11-09

- Data refreshed to 8 Nov 2026 (latest General Staff bulletin in the source dataset): total 1,606,400.
- Figures quoted in the text (day counts, rounding count, weather correlations, current-month pace, footage-model total) now fill from the data at build time.
- Mediazona named count updated to 286,000 (6 Nov). Running totals in charts now include the first bulletin's day-one losses (2,800) so they match the headline exactly.

## 2026-11-09

- Phone layout: hid the section links under the title; key-judgements scorecard, firepower-periods table and same-battle table now stack as cards.

## 2026-11-09

- Test 10 example recaptioned: frame 2 is a clear hit (code B), not a cut-away.

## 2026-11-09

- New tab: Armour vs Manpower. General Staff equipment claims (tanks, armoured vehicles, artillery, vehicles, drones) against manpower claims, monthly; rises and dips; Oryx photo-verified comparison from 28 Wayback snapshots (Jul 2022 – Nov 2026); research findings from non-Ukrainian sources.
- Data refreshed to 9 Nov 2026.

## 2026-11-09

- Armour vs Manpower: new section 05, Ukraine's armour losses from LostArmour (pro-Russian, photo-based) overlaid on Russia's (claimed and Oryx-verified), with yearly exchange ratios and a cross-check against Oryx's count of Ukrainian losses.

## 2026-12-22

- Data to 22 Dec 2026: General Staff total 1,700,473; November record 68,173; Oryx (Russia and Ukraine) and LostArmour re-collected (new script collect_counts.py).
- Added: ISW/AFP November territory (+20 km2), MI6 estimate, Kluge and Medvedev recruitment figures, ministry drone counts for full October (41,000+) and November (51,000+), Dobropillia assault.
- Findings moved: the drone-verified count now rises with the headline total (the earlier "flat at 30,000" argument is withdrawn); claims now exceed even official Russian recruitment.
- Held out: Rosstat-leak-derived figures (Mediazona 300,131; Meduza/Mediazona 700,000; CIA 700,000 of unstated basis; NATO 700,000).

## 2027-01-01

- Data to 1 Jan 2027 (bulletin date): General Staff total 1,715,836; December 58,734, down 14% on November. Oryx (Russia and Ukraine) and LostArmour re-collected.
- Added: 2026 net territory under 70 km2 (AFP/ISW to 30 Dec), Kluge force size (703,000-725,000 to mid-2026), Belousov recruitment (400,000+), General Staff 2026 year figure (506,000) to Test 8, December armour rise on the armour tab.
- build.py: a month only days old is no longer treated as the current month (charts and quoted figures report the month just ended).
- Verdicts: none moved. Judgement C stays a realistic possibility.
- Not available: AFP monthly ISW figure for December (isw.csv has no 2026-12 row); ministry drone count for December.
- Held out: Mediazona 300,131 and Meduza/Mediazona 720,000 (Rosstat leak); Rutte 700,000 dead (7 Dec, no stated basis).
- Next sweep: New Year truce (ends 1 Jan) and Orthodox Christmas truce (6-8 Jan) for battles.csv.
