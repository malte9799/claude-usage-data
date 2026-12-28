"""Recomputes the main numbers from usage-10min.csv and events.csv. Python 3, no packages needed."""
import csv, datetime as dt
from statistics import mean
P = {"claude-fable": (8, 40, 10, .2), "claude-opus": (4, 20, 5, .2), "claude-sonnet": (2, 10, 2.5, .1), "claude-haiku": (.1, .5, .125, .01)}  # $ per million tokens
t = lambda s: dt.datetime.strptime(s, "%Y-%m-%d %H:%M")
rows = []
for r in csv.DictReader(open("usage-10min.csv")):
    price = next(v for k, v in P.items() if r["model"].startswith(k))
    n = [int(r[k]) for k in ("input", "output", "cache_write", "cache_read")]
    rows.append((t(r["time_berlin"]), sum(a * b for a, b in zip(n, price)) / 1e6, sum(n)))
def total(a, b, i=1): return sum(r[i] for r in rows if a <= r[0] < b)
start, promo, reset, end = t("2026-12-21 00:00"), t("2026-12-21 20:00"), t("2026-12-23 19:00"), t("2026-12-25 13:10")
wins = []
for e in csv.DictReader(open("events.csv")):
    if e["event"].startswith("5-hour"):
        hit, opened = t(e["time_berlin"]), t(e["window_start"])
        wins.append((hit, sum(r[1] for r in rows if opened <= r[0] <= hit)))
size = lambda a, b: mean(v for h, v in wins if a <= h < b)
normal = size(t("2026-12-17 13:00"), promo)
before = size(t("2026-12-22 00:00"), reset)
after = size(reset, end)
A, B = total(start, reset), total(reset, end)
print(f"API value: {A:.0f} -> {B:.0f} ({B/A-1:+.0%})")
print(f"All tokens: {total(start, reset, 2)/1e9:.2f}B -> {total(reset, end, 2)/1e9:.2f}B")
print(f"Full 5-hour window: {before:.0f} -> {after:.0f}")
print(f"Full windows per weekly limit: {total(start, promo)/normal + total(promo, reset)/before:.1f} -> {B/after:.1f}")
