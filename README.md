# Claude Code usage before and after the holiday limit reset

Anonymous token counts from my own Claude Code transcripts, Dec 14–27, 2026. Times are Europe/Berlin. Plan in the week of Dec 21: Max 5x. Everything ran at medium effort.

I used the one-time holiday limit reset on Wed Dec 23 at 19:00, at about 99% of my weekly limit. I hit the weekly limit again on Fri Dec 25 at 13:04.

| | Before reset | After reset | Change |
|---|---|---|---|
| Value at API prices | $2,509 | $1,648 | −34% |
| All tokens | 4.61B | 2.68B | −42% |
| Size of one full 5-hour window | $312 | $308 | about the same |
| Full 5-hour windows per weekly limit | 8.9 | 5.3 | −40% |

## Files

- `usage-10min.csv`: token counts per 10 minutes, machine (A or B) and model
- `events.csv`: limit hits, start of the 2× promo and the limit reset
- `reproduce.py`: recomputes the numbers above. Run `python3 reproduce.py` in this folder; no packages needed.

There are no prompts, project names or IDs in the data.

## Limits of this data

- It comes from local transcripts, not from Anthropic's usage meter.
- Dollar values are tokens at API list prices, not what I paid. How Anthropic weighs tokens for limits is not public.
- The reset time and the 99% are my own report. They are not in the transcripts.
- One person, one week.
