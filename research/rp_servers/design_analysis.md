# Stage A: design-document analysis (D-047)

Three Chzzk GTA5 RP streamer servers, each described **on its own** (no cross-server comparison, D-047).
Lens: movement, jobs/tasks, repetitive work (노가다), role-based duties. Read as slow-play questions:
*where does game time go, who imposes it, and what does it produce?*

Sources (crawled 2026-12-06, `data/rp/raw/docs/`, manifest `manifest.csv`):
- **N** = namu.moe mirror of namu.wiki (namu.wiki itself returns 403 to this host). Fan-written, edited after the fact; treat evaluative passages ("평가") as community interpretation, not fact.
- **S** = www.bongnudo.site, the official 봉누도 2 wiki (operator-written; design intent and rules).
- The 봉누도 1 official wiki (bongnudo.kr, a Notion site) is offline; Wayback has only JS shells. 봉누도 1 is therefore documented from namu only, which is the weakest source base of the three.

Page names are given as `N:<title>` or `S:<path>` so every claim can be traced.

---

## 1. 봉누도 (season 1) — 남봉, 2024-11-26 → 12-17, ~226 players

### Movement
- Taxi was the **only public transport**, and early on taxi drivers were the social hub: drivers met everyone, police mostly cited taxi drivers (speeding, signals), EMS met crashed drivers and passengers (`N:봉누도/평가`).
- A rule banned non-work use of taxis; players bought motorbikes/cars, the taxi job collapsed, and "ordinary citizens wandered around alone meaninglessly" while only police and gangs still met people. Late in the server people without cars phoned police or the hospital to ask for rides (`N:봉누도/평가`).
- The map was split into a developed south and a neglected north with **citizenship-based movement limits** (북부 밀입국, smuggling people south). Community analysis calls this the season's main relationship-making device (`N:콩밥특별시/평가`, fn. 4–5, referring back to 봉누도).

### Jobs and repetition
- Players report 12-hour days of mining and construction on days 1–3 (YouTube comment, 478 likes; see Stage B).
- **보물섬 (treasure island)**: a daily one-hour scavenging event at 21:00 and 01:00. End-game weapons and licences dropped only there, so streamers "repeated a grind with neither broadcast value nor fun every day for an hour" (`N:봉누도/콘텐츠`, `N:봉누도/평가` §3.3).
- Space exploration content, added late, was called "copy-paste manual labour" (막노동 복붙) (`N:봉누도/평가` §4.3).

### Roles and waiting
- Police spent much of the mid-server "waiting in the police-station basement"; once taxi drivers disappeared they had little to enforce. EMS waited at worksites where people died most (`N:봉누도/평가`).
- Jewellery robberies needed **≥ 7 police on duty**, were negotiated with police in advance, had a 20-minute limit and a 60-minute cooldown (`N:봉누도/콘텐츠` §2.2). Crime therefore depended on another role's presence and on scheduling.
- A press system arrived only just before the north–south war. Until then information travelled on foot or by phone, which the wiki calls highly fatiguing (`N:봉누도/평가`).

### Reading
Idle time and scarcity of transport were **generative**. Players later remembered season 1 as having "nothing to do, so there was time left over to make your own story" (Stage B, 봉누도 2 comment, 58 likes). When a design change removed a forced dependency (taxis), movement became solitary and the duty roles (police, EMS) lost their counterparts.

---

## 2. 콩밥특별시 — 콩콩, 2025-05-25 → 06-09, ~300 players

### Movement
- Taxi was a player job with distance-based fares and surcharges (out-of-town, night, unofficial "Blackwood" surcharge). Players took the job only to use the car privately, so a ₩20M fine and a ₩10M informant reward were introduced (`N:콩밥특별시/집단 및 세력` §3.8).
- Subsidies gave almost everyone a car; by the end **one** taxi driver remained and ran at a loss without subsidy (`N:콩밥특별시/집단 및 세력` §3.8).
- Mining and logging sit far from the city in the north; access is named as a cost in itself (`N:콩밥특별시/집단 및 세력` §3.2, §3.5).

### Jobs and repetition
Eight citizen jobs: construction, mining, fishing, farming, logging, gardening, delivery, taxi (`N:콩밥특별시/집단 및 세력` §3). The wiki describes each by **how sociable its repetition is**:
- **Construction (노가다/야가다)**: teams of up to four, driving around the city. It was "the alpha and omega of 콩밥", ideal for making acquaintances. The main gangs (빅딕, 움파룸파, 골드문) and the garage crew were founded by people who met at the construction site. The community calls the "cooperative 노가다 system" the server's main group-building device (`N:콩밥특별시/평가` §1.1.5, fn. 6).
- **Mining**: remote, long repetition; "normal people leave quickly", but the 광능아 mined from 14:00 to 04:00. The host drove a water-cannon truck into the mine to beg them to try other jobs. Because many people did the same task in one place, they could talk, and this became the 금속노조 group (`§3.2`).
- **Fishing**: solo but co-located, so small talk is optional (`§3.3`).
- **Farming**: highest skill ceiling, can run at a loss (rental fees), and players are spread apart, so they need radios to talk. From day 4 it lost to delivery and became an attraction or a gang base (`§3.4`).
- **Delivery**: solo, always available, efficient; the mid- and late-server default, and "rarely brings you into contact with anyone" (`§3.7`).
- **Gardening**: "literally mowing endlessly respawning grass; there is no content at all" (`§3.6`).

### Labour price of play
- Community calculation: in 봉누도 a basic weapon cost about **2 minutes** of labour (≈ ₩3M/h, weapon ≈ ₩100k). In 콩밥특별시 it cost about **70 minutes** (≈ ₩7M/h, weapon ≈ ₩8.5M) (`N:콩밥특별시/평가` fn. 8). This is reported as a design fact of this server, not as a comparison result.
- High fines (₩4M for a red light, ₩10M for a prank call) made players avoid small police interactions (`fn. 11`). Gangs spent days on delivery or mining "to survive" instead of doing gang activity (`§1.2`).
- Crime content had to be queued: gangs "lined up waiting their turn", and some killed the queue in frustration (`N:콩밥특별시/평가`).

### Roles
- Police were recruited without interview and mostly without experience. The first chiefs burned out: a YouTube comment (315 likes) describes the chief "working only, like an NPC, sighing and smoking more and more".
- EMS was overused during wars, which had no clear structure (`N:콩밥특별시/평가`).

### Reading
Repetition was **social infrastructure** when it was co-located and cooperative (construction, mining). It isolated people when it was efficient and solo (delivery). The server's slowness came from the price of play (labour per weapon or fine) more than from distance.

---

## 3. 봉누도 2 — 남봉, 2026-09-14 → 10-04, 240 players

### Design intent (operator, `S:` pages and the 2026-08-13 briefing)
- **Stress HUD**: "a fatigue concept that limits repeatedly doing one action to pile up money". At ≥ 90 % stress, citizen production and group activities are locked (`S:system/basic/stress`). Public-service work does not raise stress. The stated aim was to stop season-1 players spending most of their playtime on labour, with wages raised so earnings stayed similar (`N:봉누도 2` §5.1).
- Fullness cap: eating or drinking is blocked above 95 % (`S:system/life-character/fullness-system`).
- **Cooldowns on job rerolls**: cancelling a construction job locks new jobs for 5 minutes (`S:content/citizen/construction-work`). Randomised job routes carry a cooldown so players cannot reroll for the best route (`N:봉누도 2` §6.1).
- **Expertise (전문성)**: repeating a job raises its pay (construction) or bite speed (fishing) (`S:content/citizen/*`). Repetition is therefore rewarded within the stress cap.

### Movement
- **Spawn choice**: players start at a bus stop near a job area. A free bus line, driven by the host-mayor himself, ran only for the first three days (`S:system/spawn-points`, `N:봉누도 2` §5.3).
- **Bike rental** for players without cars, one bike each, with a fee for remote return (`S:system/movement-transport/bike-rental`).
- A **driving licence** (13-step practical test) is required for driving jobs; unlicensed work is possible but risks fines (`N:봉누도 2` §5.3, `S:content/citizen/construction-work`).
- Vehicle durability lowers speed, engine oil acts as a shield, and work vehicles must be refuelled and repaired by their user. This links movement to the transit/maintenance corporation (교통정비공사) (`S:public-service/transport-maintenance`).
- Taxi and repair were merged into a public role (교통정비공사). On day 1 call waits reportedly exceeded 20 minutes (경향게임스, 2026-09-15). Late in the server, once everyone owned a car, its members "had nothing to do" and staged attractions (Stage B comment, 176 likes).

### Jobs and repetition
- Eight citizen jobs: transport, mining, street cleaning, logging, cooking, fishing, construction, pressure-washing (`S:content/citizen`).
- **Logging protest**: logging paid so little that one player dragged a log along the highway from the northern logging camp to city hall for two real hours (21:27–23:22). The mayor raised logging pay 2–3× on 9-20 (`N:봉누도 2` §6.1). Repetitive labour and slow movement were turned into a public performance and changed the design.
- **Fishing** became the early networking spot because "there is less movement than in other activities, so more time to talk" (`N:봉누도 2` §6.1).
- Despite the stress cap, the community verdict is that the economy demanded labour. "A week of the three-week server was spent as a money-making machine" (`N:봉누도 2/평가` §3.3). The server earned the nickname "WWE-하지 마 서버", meaning a server where work leaves no time for staged drama. Food businesses' NPC sale prices sat below construction wages; primary producers had to "work all day like NPCs" (`ibid.`).

### Roles
- Every public role got an in-game **MDT** (dashboard, dispatch, staff chat). The wiki credits the UI with easing a workload that was heavy from day 1 (`S:public-service/*`, `N:봉누도 2/평가`).
- **Police**: outnumbered by gangs and overloaded, with "no time to interact with other factions off duty" (`N:봉누도 2/평가` §3.3). Repeated call-outs created by reputation-farming wore them down (`§3.1`).
- **Press**: articles move player reputation, so reputation-seekers chased reporters. Reporters "suffered hard labour like a gamer plagued by random encounters" (`N:봉누도 2/평가`).
- **EMS**: revive and treatment are timing minigames. A "give up revival" button appears after 5 minutes and hospital respawn after 15, so a downed player's wait is bounded by design (`N:봉누도 2` §5.1, `S:public-service/ems`).
- **City hall** (host and guides) handles disputes in-game instead of through out-of-character calls (`S:public-service/city-hall`).

### Reading
This server is the most explicitly *designed against* repetition (stress cap, cooldowns, merged transit role). Yet the community account is that labour crowded out RP: time spent working left no slack for the unplanned encounters that season 1's idle time produced. The logging walk is the clearest case of a player re-authoring imposed slowness into meaning.

---

## Cross-cutting codes for Stage B/C (not a comparison)
These are the categories the system descriptions point to, used to read comments, chat and transcripts:
1. **Forced co-presence**: taxis, co-located jobs, queues. Slowness that makes people meet.
2. **Solo efficiency**: delivery, private cars. Faster, but isolating.
3. **Gatekeeping by another role**: crime needs police on duty; revival needs EMS; reputation needs the press. Waiting created by the role structure.
4. **Price of play**: labour minutes per weapon, fine, or meal. Slowness as an economic exchange rate.
5. **Re-authored slowness**: protest walks, mining marathons, fishing small talk. Slowness the player chooses or turns into content.
