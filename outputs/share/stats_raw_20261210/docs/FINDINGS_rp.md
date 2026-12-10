# RP servers — 봉누도 · 봉누도 2 · 콩밥특별시 (draft, 2026-12-06)

Requested by 하혜린. Decision log: D-047. Each server is described on its own; the request is **not** a comparison.
Lens: movement, tasks/jobs, repetitive work (노가다), role-based duties, read through the project's slow-play question:
*who authors the slowness, and what does it produce?*

| Layer | What | Status |
|---|---|---|
| A. Design documents | 173 pages: namu.moe (84), bongnudo.site (86), wwme.kr (3) | done → `design_analysis.md` |
| A. Roster | streamer → RP → group → role class, from wwme.kr + namu group lists | done → `data/rp/processed/roster.csv` |
| B. YouTube | 36 searches, 1,351 videos found; 1,040 labelled to a server with comments; 106,638 comments | collected; lexicon v0.2 **unvalidated** |
| C. Chzzk VODs | replay inventory of rostered channels → role × phase sample → ASR + replay chat | inventory running; ASR waits for a free GPU |

---

## Short version (per server)

**봉누도 (2024).** Scarce transport and idle time made people meet. Taxis were the only public transport and became the social hub. When non-work taxi use was banned and everyone bought vehicles, movement turned solitary and police and EMS were left waiting. The daily one-hour treasure-island grind is remembered as joyless repetition. Viewers later describe this season's emptiness as what *made room* for stories.

**콩밥특별시 (2025).** Repetition was the social infrastructure. Cooperative construction teams of four and the co-located mine produced the server's main gangs and a miners' union. Efficient solo work (delivery) isolated people. The slowness that players felt was mainly a *price*: about 70 minutes of labour for a basic weapon, and fines high enough that players avoided small police interactions.

**봉누도 2 (2026).** The most explicitly anti-grind design: a stress cap on production, job-reroll cooldowns, bike rental, bus-stop spawns, a merged taxi/repair public corporation, and MDT dashboards for every public role. The community verdict is still that the economy demanded labour ("a week of three spent as a money machine"; nickname "WWE-하지 마 서버"). Police and press were overloaded. The clearest act of re-authoring slowness is a player who dragged a log for two real hours to city hall in protest, after which logging pay was raised.

Details and sources: `design_analysis.md`.

---

## B. YouTube comments (provisional)

Corpus: videos found by Korean searches (server name; server name + 노가다 / 낚시 / 채광 / 택시 / 운전 / 경찰 / EMS / 알바 / 지루). Each video is labelled to a server from its title. "봉누도 2일차" counts as season 1, and season-2 labels require a post-August-2026 upload. Inline replies only (≤ 5 per thread, D-040).

| Server | Videos | Comments |
|---|---|---|
| 봉누도 | 321 | 43,895 |
| 봉누도 2 | 361 | 35,655 |
| 콩밥특별시 | 358 | 27,088 |

Codes per 1,000 comments (`outputs/rp/yt_code_rates.csv`). **Lexicon v0.2 has not been hand-checked.** Reading 12 hits per code showed that MOVE and DUTY catch character names and timestamps, so read these numbers as orders of magnitude only. Each server's row stands alone; the rows are not tested against each other.

| Server | MOVE | JOB | REP | WAIT | DUTY | SLOW_NEG | SLOW_POS |
|---|---|---|---|---|---|---|---|
| 봉누도 | 15.7 | 1.6 | 2.4 | 4.5 | 9.3 | 1.8 | 9.2 |
| 봉누도 2 | 15.4 | 4.8 | 5.6 | 5.5 | 13.6 | 2.1 | 5.6 |
| 콩밥특별시 | 15.0 | 4.6 | 7.2 | 4.8 | 10.4 | 2.3 | 6.3 |

What the most-liked flagged comments say (quotes are verbatim, like counts in brackets):

- **봉누도**
  - Labour as the unseen bulk of play: "1, 2, 3일차 매일 12시간 광산일과 건설 작업에만 몰두하며 일만 했기 때문" [478].
  - Waiting as loyalty: "태워줄게 기다려 한마디에 30분 넘게 기다리면서 의리 지키고" [500].
- **봉누도 2**
  - The logging walk is retold as protest: "통나무를 들고 북부에서 남부까지 현실 시간 2시간동안 직접 걸어오면서" [436].
  - Several comments argue that labour crowded out story: "단순노동으로만 1주일 내내 뺑이치는데 무슨 서사가 생기겠음.. 한가해야 돌아다니면서 … 서사가 생기는거지" [64]. "봉누도1은 할 게 없어서 시간이 남으니 각자 자기만의 서사를 만드는 게 가능했음" [58].
  - Role idleness late in the server: "교정공은 … 다들 차 한 대씩 뽑고 다니기 시작해서 할게 없어가지고" [176].
  - Role overload early: taxi call queues on day 1 [306].
- **콩밥특별시**
  - Repetition remembered as companionship: "야가다팟 같이 놀던 …" [1,727], "야가다팟에서 같이 다녔던 뿡뿡이 입니다" [897].
  - Duty as burnout: "누구보다 노는걸 좋아하는 사람이 npc처럼 일만하고, 한숨쉬고 담배피는 횟수가 늘어서" [315], about the police chief.
  - Movement as an event: a taxi driver who drove a customer to the mine and was robbed [2,136].

Reading across the three accounts (not a ranking): positive memories of repetition attach to **co-presence** (taxi rides, construction crews, the mine, fishing). Negative ones attach to **labour that displaces encounter** (봉누도 2's economy) or **duty without counterpart** (idle police, idle transit workers).

---

## C. Streamer speech and live chat (done 2026-12-07/09)

- 59 VODs (557 h) transcribed. Replay chat for all 59 VODs (2.24 M messages).
- Lexicon rates per 60 s window by role: `outputs/rp/asr_*`, `outputs/rp/chat_*`.
- LLM activity and voluntariness codes per window plus KOTE emotions. **Early vs late comparison of the same situation within each server:** `outputs/vif/RESULTS_vif.md` (last section) and `outputs/vif/rp_phase_*`.
- Summary of that comparison:
  - Citizen labour time front-loads on every server (콩밥특별시 14 % → 2 % of minutes); social RP and conflict take its place.
  - Public-role duty is coded as more forced late in the run.
  - The same waiting or job minute draws fewer bored or negative chat reactions late. Streamers voice more tiredness than boredom.
  - Exploratory only: 12–14 VODs per server, mostly different streamers early and late.

## Caveats
- Namu pages are fan-written, after the fact, and opinionated. They are used here as *community interpretation*, with design facts cross-checked against bongnudo.site where possible (봉누도 2 only).
- 봉누도 season 1's official wiki is gone; its design account rests on namu only.
- YouTube is clip and highlight culture: commenters see edited, dramatic moments, so repetition is under-shown by construction. Layer C (full VODs) is the check on that.
- The lexicon is unvalidated. A hand check needs at least 50 items per code per server, drawn from `data/rp/coded/yt_check_sample.csv`.
