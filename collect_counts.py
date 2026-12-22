#!/usr/bin/env python3
"""Refresh the hand-collected equipment counts.

- LostArmour (Russian, pro-war): monthly totals of Ukrainian losses for the last N months.
- Oryx: today's totals for Russian losses (appended to oryx.csv) and Ukrainian losses (oryx_ua.json).

Usage: .venv/bin/python collect_counts.py [months]   (default 7)
"""
import calendar
import datetime as dt
import html
import json
import pathlib
import re
import ssl
import sys
import time
import urllib.request

import certifi
import pandas as pd

STATIC = pathlib.Path(__file__).resolve().parent / "data" / "static"
ORYX_RU = "https://www.oryxspioenkop.com/2022/02/attack-on-europe-documenting-equipment.html"
ORYX_UA = "https://www.oryxspioenkop.com/2022/02/attack-on-europe-documenting-ukrainian.html"
LA_LISTS = ["armour", "mraps", "auto", "artd", "mdst"]
CTX = ssl.create_default_context(cafile=certifi.where())


def get(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            return urllib.request.urlopen(req, timeout=120, context=CTX).read().decode("utf-8", "ignore")
        except Exception:
            if attempt == 2:
                raise
            time.sleep(5)


def lostarmour(months):
    path = STATIC / "lostarmour_monthly.csv"
    la = pd.read_csv(path).set_index("month")
    today = dt.date.today()
    y, m = today.year, today.month
    wanted = []
    for _ in range(months):
        wanted.append((y, m))
        y, m = (y - 1, 12) if m == 1 else (y, m - 1)
    for y, m in reversed(wanted):
        a, b = f"{y}-{m:02d}-01", f"{y}-{m:02d}-{calendar.monthrange(y, m)[1]:02d}"
        for c in LA_LISTS:
            found = re.search(r"Всего:\s*(\d+)", get(f"https://lostarmour.info/{c}?date_from={a}&date_to={b}"))
            if not found:
                sys.exit(f"LostArmour: no total on {c} {a}; page layout may have changed. Nothing written.")
            la.loc[f"{y}-{m:02d}", c] = int(found.group(1))
            time.sleep(0.6)
    la.sort_index().astype(int).reset_index().to_csv(path, index=False)
    return la.sort_index().tail(months)


def oryx_text(url):
    t = re.sub(r"<[^>]+>", " ", html.unescape(get(url)))
    return re.sub(r"\s+", " ", t)


def total(text, *names):
    for name in names:
        found = re.search(re.escape(name) + r"[^(]{0,40}\(\s*(\d+)", text)
        if found:
            return int(found.group(1))
    raise SystemExit(f"Oryx: could not find {names}; page layout may have changed.")


def header(text, country):
    return int(re.search(country + r" - (\d+), of which", text).group(1))


def acv(text):
    return int(re.search(r"Losses of Armoured Combat Vehicles[^-]*- (\d+)", text).group(1))


def oryx():
    today = dt.date.today().isoformat()
    ru = oryx_text(ORYX_RU)
    art = (total(ru, "Self-Propelled Artillery") + total(ru, "Towed Artillery")
           + total(ru, "Rocket and Missile Artillery", "Multiple Rocket Launchers"))
    row = dict(date=today, tanks=total(ru, "Tanks"), acv=acv(ru), art=art, source=ORYX_RU)
    ox = pd.read_csv(STATIC / "oryx.csv")
    ox = pd.concat([ox[ox.date != today], pd.DataFrame([row])]).sort_values("date")
    ox.to_csv(STATIC / "oryx.csv", index=False)

    ua = oryx_text(ORYX_UA)
    out = dict(date=today, all=header(ua, "Ukraine"), acv=acv(ua), tanks=total(ua, "Tanks"),
               afv=total(ua, "Armoured Fighting Vehicles"), ifv=total(ua, "Infantry Fighting Vehicles"),
               apc=total(ua, "Armoured Personnel Carriers"), imv=total(ua, "Infantry Mobility Vehicles"),
               spa=total(ua, "Self-Propelled Artillery"), towed=total(ua, "Towed Artillery"),
               rocket=total(ua, "Rocket and Missile Artillery", "Multiple Rocket Launchers"),
               trucks=total(ua, "Trucks"), url=ORYX_UA)
    (STATIC / "oryx_ua.json").write_text(json.dumps(out) + "\n")
    return row, out, header(ru, "Russia")


if __name__ == "__main__":
    ru, ua, ru_all = oryx()
    print("Oryx Russia:", ru["tanks"], "tanks,", ru["acv"], "armoured,", ru["art"], "artillery,", ru_all, "all")
    print("Oryx Ukraine:", ua["all"], "all,", ua["acv"], "armoured")
    print(lostarmour(int(sys.argv[1]) if len(sys.argv) > 1 else 7).to_string())
