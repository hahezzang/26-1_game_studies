# SYNTHETIC TEST DATA — NOT REAL REDDIT OR GAMEFAQS DATA

Every file under this directory is **synthetic**, written by hand to test `scripts/validate_data.py`.

- No row describes a real Reddit or GameFAQs post, comment, topic, board, user, subreddit, query, or URL.
- IDs start with `SYN-`, the subreddit is `SYNTHETIC_TEST`, the board is `SYNTHETIC_TEST_BOARD`, comment bodies read `SYNTHETIC TEST TEXT - not a real Reddit comment`, and memo/notes columns say `SYNTHETIC ROW`.
- The code tokens attached to synthetic comments only exercise the validator. They are **not** coding results or research findings.

Never copy these files into `data/` or `research/`, and never cite them in outputs.

`valid/` is a fixture that should pass validation. Invalid cases are made inside `tests/test_validate_data.py` by changing one value of the valid fixture in a temporary directory.
