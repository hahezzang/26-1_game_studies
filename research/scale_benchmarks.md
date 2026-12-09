# Sample-size benchmarks from published YouTube studies

Compiled 2026-12-01 by an agent literature scan (D-039). Numbers are only those stated in the papers. Verification: **FT** = full text read; **PP** = author preprint read; **DOI\*** = DOI from an index, publisher page not opened; *not verified* = full text not opened. Re-check any figure before citing it in the paper.

## Studies

| # | Study | Videos | Comments | Transcripts | Hand-coding / agreement |
|---|---|---|---|---|---|
| 1 | Vanderhoef & Payne 2022, *Game Studies* 22(3) (FT) | not stated (purposive) | quoted posts | no | interpretive |
| 2 | Felczak 2025, *Game Studies* 25(1) (FT) — "git gud" Elden Ring; title search, >50k views | not stated | not stated | watched, field notes | interpretive |
| 3 | Hoch 2025, *Eludamos* 16(2), doi:10.7557/ejcgc.v16i2.8016 (FT) | 4 review videos | 400 (100/video, top-level + ≤10 replies) | no | 400, no agreement |
| 4 | Puente Bienvenido et al. 2021, *Rev. Humanidades Digitales* 6 (FT) — Cyberpunk 2077 | 34 | >5,525 → 3,077 filtered | observed | 3,077, 32 codes, no agreement |
| 5 | Jacobs & Duyvestijn 2019, DiGRA (FT) — "[title] review" queries for 100 random games | frame 3,362 → 150 coded | metadata only | watched (25 h) | 150 videos, 1 coder |
| 6 | Walker, Slater & Kafai 2019, CSCL (FT) — 9 Minecraft queries, top 50 each | 433 | 546,034 (all) → keyword subset >27,000 | no | 518 coded |
| 7 | Tang, Bai & Gan 2025, *Front. Psychol.* 16, doi:10.3389/fpsyg.2025.1625671 (FT) — Black Myth: Wukong | not stated | 7,604 | no | 200 double-coded, κ = 0.81 |
| 8 | Zhang, Zhou & Pu 2024, *PLOS ONE* 19(10) e0311317 (FT) — Genshin Impact | not stated | 21,941 (~latest 1,000/video) | no | automated |
| 9 | Smith et al. 2025, *Sci. Rep.* 15, doi:10.1038/s41598-025-01482-5 (FT) — loot boxes, preregistered | 22,697 | statistics only | no | all videos screened |
| 10 | Döring & Mohseni 2020, *SCM* 9(1), doi:10.5771/2192-4007-2020-1-62 (FT) | ~80–84 | 8,000 (100 newest top-level/video, no replies) | no | all 8,000; reliability on 160 |
| 11 | Madden, Ruthven & McMenemy 2013, *J. Doc.* 69(5), doi:10.1108/JD-06-2012-0078 (PP) | 60 | 66,637 (all) | no | iterative; κ = 0.608 on 200 |
| 12 | Thelwall, Sud & Vis 2012, *JASIST* 63(3), DOI\* 10.1002/asi.21679 (PP) | 40,997 | ≤1,000/video; ~1.24M scored | no | SentiStrength vs 3,407 human-coded |
| 13 | Thelwall 2018, *IJSRM* (PP) — query sets tested for ~90% precision | 36,702 (case) | all | no | term-frequency comparison |
| 14 | Siersdorfer et al. 2010, WWW, DOI\* 10.1145/1772690.1772781 (*not verified*) | ~67K | >6M | no | — |
| 15 | Horta Ribeiro et al. 2020, FAT\* (FT, arXiv v4) | 330,925 | 72,069,878 (all) | captions, all videos | channel labels, 75.6% agreement |
| 16 | Ottoni et al. 2018, WebSci, DOI\* 10.1145/3201064.3201081 (FT, arXiv) | 3,731 + 3,942 baseline | 5.07M + 12.52M, replies included | captions, all videos | automated |
| 17 | Papadamou et al. 2021, CSCW (FT, arXiv v7) | ~6.5K + ~5.7K control | top 1K/video + replies | transcripts, all videos | 1,000 videos by 1 author; κ = 0.69 on terms |
| 18 | Hussein, Juneja & Mitra 2020, PACM HCI 4(CSCW1), DOI\* 10.1145/3392854 (FT) | 2,943 unique | not collected | watched | all 2,943; κ = 0.80 on 158 |

## Ranges

- **Qualitative game/discourse studies:** 4–150 videos (Minecraft 433 at the top); 400–66K comments; 400–8,000 hand-coded; agreement sets 100–200; no ASR.
- **Computational studies:** 3.7K–331K videos; 5–72M comments at thousands-of-videos scale; transcripts, when used, cover every video (Ottoni, Papadamou, Ribeiro).

## Implication for this project (agent recommendation, adopted in D-039)

About 2,000–3,000 long-form videos, all comments with replies, ASR for every in-scope video, 2,000–4,000 hand-coded comments with a double-coded set of ~200. This is above every qualitative game study found and at the low end of the computational studies that combine transcripts and comments.

Closest precedents: Walker et al. 2019 (keyword queries + all comments + coded subset → Frame B), Thelwall 2018 (tested query sets, term-rate comparison → Frame A), Ottoni et al. 2018 / Papadamou et al. 2021 (target vs baseline sets with transcripts + all comments).

Not found: a peer-reviewed YouTube-comment study of Death Stranding "walking simulator" discourse, or a gaming-specific YouTube toxicity study.
