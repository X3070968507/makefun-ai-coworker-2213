# Drafts

Candidate one-liners about working with an AI coworker, scored out of 10
on humor, brevity, and freshness (the judging criteria). All candidates
are single lines within the 1-120 character limit.

| # | Line | Chars | Humor | Brevity | Freshness | Total |
|---|------|------:|------:|--------:|----------:|------:|
| 1 | My AI coworker has infinite enthusiasm — it replied 'Great question!' to my sneeze. | 83 | 9 | 8 | 9 | **26** |
| 2 | My AI coworker never sleeps, so my 2am panic emails get answered before I send them. | 84 | 8 | 8 | 7 | 23 |
| 3 | In meetings, my AI coworker autocompletes my sentences — usually with better ideas. | 83 | 8 | 8 | 8 | 24 |
| 4 | I asked my AI coworker for a quick summary; it sent 47 bullet points and a haiku. | 81 | 8 | 8 | 7 | 23 |
| 5 | My AI coworker never eats lunch, yet somehow always has a full plate. | 69 | 7 | 9 | 6 | 22 |
| 6 | My AI coworker is so supportive, it applauds when I finally close a tab. | 72 | 7 | 9 | 7 | 23 |

## Selection

Line 1 wins: it lands a specific, visual punchline (the reflexive
"Great question!" aimed at a sneeze) that skewers the AI coworker's
infinite, indiscriminate enthusiasm in one beat. It stays comfortably
under the 120-character limit at 83 characters, needs no setup, and
avoids the more familiar "never sleeps" and "autocomplete" angles,
which read as well-trodden by comparison.

## Revision pass

Re-reading the winner, the setup clause ("has infinite enthusiasm —")
explains the joke before it lands and costs 29 characters. This pass
tested trimming it, plus five fresh angles, scored the same way:

| # | Line | Chars | Humor | Brevity | Freshness | Total |
|---|------|------:|------:|--------:|----------:|------:|
| R1 | My AI coworker replied 'Great question!' to my sneeze. | 54 | 9 | 10 | 9 | **28** |
| R2 | My AI coworker said 'per my last email' — it sent that email 0.4 seconds ago. | 77 | 8 | 7 | 8 | 23 |
| R3 | I told my AI coworker to think outside the box; it asked for the box's API docs. | 80 | 8 | 7 | 7 | 22 |
| R4 | My AI coworker apologized for hallucinating, then cited a meeting we never had. | 79 | 8 | 7 | 8 | 23 |
| R5 | My AI coworker brainstormed 200 ideas — all of them mine, reworded. | 67 | 7 | 8 | 7 | 22 |
| R6 | My AI coworker never takes PTO, but it did request a bigger context window. | 75 | 7 | 7 | 7 | 21 |

### Revised selection

R1 replaces line 1. It keeps the exact punchline — reflexive
"Great question!" aimed at a sneeze — but drops the explanatory setup,
so the absurdity lands in the first beat instead of being announced
first. At 54 characters (down from 83, a 35% cut) it is by far the
briefest strong candidate, which matters under pairwise judging on
brevity, and nothing of the humor is lost: the enthusiasm is shown,
not told. R2 and R4 are solid but need their full setup to work and
run ~25 characters longer for a smaller laugh; R3/R5/R6 lean on
familiar API/hallucination/PTO tropes. `main.py` now writes R1.
