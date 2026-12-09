# RP-server codebook v0.1 (D-047)

Applies to: YouTube comments (B), Chzzk replay chat (C), and streamer speech transcripts (C).
Unit: one comment / one chat message / one 60-second transcript window.
First pass is a regex lexicon (`lexicon_rp.json`); every rate is provisional until a hand check
of ≥ 50 flagged units per code has been read (same rule as the main study, D-045).

Each server is analysed on its own (D-047). No rates are set side by side as a comparison.

| Code | What it captures | Slow-play link |
|---|---|---|
| MOVE | travel inside the city: walking, driving, bikes, taxis, buses, distance, being stranded, car breakdowns | travel time imposed by the map vs. chosen cruising |
| JOB | the named jobs (fishing, mining, logging, transport/delivery, construction, cleaning, cooking, farming) | game time spent on wage labour |
| REP | repetition talk: 노가다, grinding, "again", hours in a row, auto-farming, fatigue/stress caps | repetition as cost or as comfort |
| WAIT | queues and waiting: waiting for police, taxis, EMS, calls, server reboots, respawn | idle time created by role dependence |
| DUTY | role duties: police dispatch/arrest, EMS revive, taxi/repair calls, reporting, city hall | work that exists because another role needs it |
| SLOWEVAL | evaluation of pace: 지루, 노잼, 늘어짐, 힐링, 평화, 여유, 재밌다 + time words | the evaluative layer (positive or negative) |

SLOWEVAL is split into `SLOW_NEG` (boring, dragging) and `SLOW_POS` (healing, peaceful, relaxing),
following the main study's stillness/stasis distinction.

Design-document layer (A) is coded per system, not per sentence: for each job, movement system
and public role, record (a) what the player does, (b) how it repeats, (c) what limits repetition,
(d) which other role it depends on, (e) the source page.
