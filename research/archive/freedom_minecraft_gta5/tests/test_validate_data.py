"""Tests for scripts/validate_data.py.

All data used here is SYNTHETIC (tests/fixtures/synthetic/). Run with either
    python -m unittest discover -s tests -v
or
    python -m pytest tests
"""

import csv
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_data as vd  # noqa: E402

FIXTURE = REPO_ROOT / "tests" / "fixtures" / "synthetic" / "valid"
TABLES = ("search_log", "screening_log", "threads", "comments")


def fixture_paths(directory: Path) -> dict:
    paths = vd.default_paths(REPO_ROOT)
    for name in TABLES:
        paths[name] = directory / f"{name}.csv"
    return paths


def run_on(directory: Path) -> vd.Report:
    return vd.run(fixture_paths(directory), vd.Report())


def messages(report: vd.Report, level: str = "ERROR") -> str:
    return "\n".join(str(i) for i in report.issues if i.level == level)


class SyntheticFixtureCase(unittest.TestCase):
    """Copies the valid fixture to a temp dir so one cell can be broken per test."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="synthetic_"))
        for name in TABLES:
            shutil.copy(FIXTURE / f"{name}.csv", self.tmp / f"{name}.csv")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, table: str, row_id: str, **changes):
        """Set columns on the row whose first column equals row_id."""
        path = self.tmp / f"{table}.csv"
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            header, rows = reader.fieldnames, list(reader)
        hit = False
        for row in rows:
            if row[header[0]] == row_id:
                row.update(changes)
                hit = True
        self.assertTrue(hit, f"{row_id} not in {table}")
        for key in changes:
            if key not in header:
                header.append(key)
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=header)
            writer.writeheader()
            writer.writerows(rows)

    def assertError(self, pattern: str):
        report = run_on(self.tmp)
        self.assertRegex(messages(report), pattern)


class TestValidFixture(SyntheticFixtureCase):
    def test_valid_fixture_has_no_errors_or_warnings(self):
        report = run_on(self.tmp)
        self.assertEqual(report.issues, [], messages(report) + messages(report, "WARNING"))

    def test_fixture_is_labelled_synthetic(self):
        for name in TABLES:
            text = (FIXTURE / f"{name}.csv").read_text(encoding="utf-8")
            self.assertIn("SYN", text)
            self.assertNotIn("reddit.com", text.lower())


class TestThreads(SyntheticFixtureCase):
    def test_gta_environment_must_match_game(self):
        self.edit("threads", "SYN-T2", environment="Minecraft")
        self.assertError(r"environment 'Minecraft' does not belong to game 'GTA V'")

    def test_environment_enum(self):
        self.edit("threads", "SYN-T2", environment="GTA")
        self.assertError(r"environment: 'GTA' not in")

    def test_missing_required_value(self):
        self.edit("threads", "SYN-T1", access_method="")
        self.assertError(r"access_method: required value is empty")

    def test_datetime_format(self):
        self.edit("threads", "SYN-T1", created_utc="1740830400")
        self.assertError(r"created_utc: expected ISO 8601 UTC")

    def test_retrieved_before_created(self):
        self.edit("threads", "SYN-T1", retrieved_utc="2024-01-01T00:00:00Z")
        self.assertError(r"retrieved_utc is earlier than created_utc")

    def test_query_must_be_logged(self):
        self.edit("threads", "SYN-T1", query="SYNTHETIC UNLOGGED QUERY")
        self.assertError(r"not found in search_log")

    def test_included_thread_needs_screening_decision(self):
        self.edit("screening_log", "SYN-X1", decision="defer", inclusion_criteria_met="")
        self.assertError(r"'SYN-T1' is 'included' but has no include decision")

    def test_identity_column_rejected(self):
        self.edit("threads", "SYN-T1", author="SYNTHETIC_USER")
        self.assertError(r"identity column 'author' is not allowed")

    def test_contemporary_window_warning(self):
        self.edit("threads", "SYN-T1", created_utc="2019-01-01T00:00:00Z")
        report = run_on(self.tmp)
        self.assertRegex(messages(report, "WARNING"), r"outside provisional window")


class TestComments(SyntheticFixtureCase):
    def test_unknown_code(self):
        self.edit("comments", "SYN-C1", human_codes="C2|C9")
        self.assertError(r"code 'C9' is not defined in codebook")

    def test_unregistered_inductive_code(self):
        self.edit("comments", "SYN-C1", human_codes="C2|IND.synthetic_new_code")
        self.assertError(r"'IND.synthetic_new_code' is not defined")

    def test_single_value_dimension(self):
        self.edit("comments", "SYN-C1", human_codes="C2|C6.positive|C6.negative")
        self.assertError(r"C6 allows one value per comment")

    def test_approved_requires_human_codes(self):
        self.edit("comments", "SYN-C2", review_status="approved")
        self.assertError(r"review_status=approved requires coding_status=human_coded")

    def test_human_coded_requires_codes(self):
        self.edit("comments", "SYN-C4", human_codes="")
        self.assertError(r"coding_status=human_coded but human_codes is empty")

    def test_orphan_parent(self):
        self.edit("comments", "SYN-C2", parent_id="SYN-C404")
        self.assertError(r"parent_id 'SYN-C404' is neither the thread nor a known comment")

    def test_depth_consistency(self):
        self.edit("comments", "SYN-C2", depth="3")
        self.assertError(r"depth 3 != parent depth 0 \+ 1")

    def test_parent_in_other_thread(self):
        self.edit("comments", "SYN-C4", parent_id="SYN-C1", depth="1")
        self.assertError(r"parent 'SYN-C1' belongs to a different thread")

    def test_unknown_thread(self):
        self.edit("comments", "SYN-C3", thread_id="SYN-T404", parent_id="SYN-T404")
        self.assertError(r"thread_id 'SYN-T404' not found in threads")

    def test_duplicate_comment_id(self):
        self.edit("comments", "SYN-C3", comment_id="SYN-C1")
        self.assertError(r"comment_id: duplicate value 'SYN-C1'")


class TestScreeningLog(SyntheticFixtureCase):
    def test_include_needs_all_criteria(self):
        self.edit("screening_log", "SYN-X1", inclusion_criteria_met="I1|I2")
        self.assertError(r"criteria not met: \['I3', 'I4', 'I5'\]")

    def test_exclude_needs_reason(self):
        self.edit("screening_log", "SYN-X2", exclusion_reasons="")
        self.assertError(r"decision=exclude requires at least one exclusion reason")

    def test_duplicate_needs_reference(self):
        self.edit("screening_log", "SYN-X2", exclusion_reasons="E3")
        self.assertError(r"E3 \(duplicate\) requires duplicate_of")

    def test_unknown_criterion(self):
        self.edit("screening_log", "SYN-X2", exclusion_reasons="E9")
        self.assertError(r"unknown criterion 'E9'")

    def test_unknown_search_id(self):
        self.edit("screening_log", "SYN-X2", search_id="SYN-S404")
        self.assertError(r"search_id 'SYN-S404' not found in search_log")

    def test_include_requires_specific_environment(self):
        self.edit("screening_log", "SYN-X3", environment="unclear")
        self.assertError(r"requires a specific environment")

    def test_platform_must_match_search(self):
        self.edit("screening_log", "SYN-X1", source_platform="reddit")
        self.assertError(r"source_platform 'reddit' differs from search SYN-S1")

    def test_include_requires_relevant_discussion(self):
        self.edit("screening_log", "SYN-X1", discussion_relevance="incidental")
        self.assertError(r"requires discussion_relevance in \['direct', 'substantive'\]")

    def test_thread_date_format(self):
        self.edit("screening_log", "SYN-X1", thread_date="03/01/2025")
        self.assertError(r"thread_date: expected date YYYY-MM-DD")

    def test_included_thread_outside_window_warns(self):
        self.edit("screening_log", "SYN-X1", thread_date="2014-06-01")
        report = run_on(self.tmp)
        self.assertRegex(messages(report, "WARNING"), r"outside sampling window")

    def test_edition_enum(self):
        self.edit("screening_log", "SYN-X1", edition="Pocket")
        self.assertError(r"edition: 'Pocket' not in")

    def test_unknown_signal(self):
        self.edit("screening_log", "SYN-X1", relevance_signals="S1|S7")
        self.assertError(r"unknown criterion 'S7'")

    def test_include_without_signals_warns(self):
        self.edit("screening_log", "SYN-X1", relevance_signals="")
        report = run_on(self.tmp)
        self.assertRegex(messages(report, "WARNING"), r"included without any relevance_signals")

    def test_include_with_moderation_sense_warns(self):
        self.edit("screening_log", "SYN-X3", mod_sense="moderation")
        report = run_on(self.tmp)
        self.assertRegex(messages(report, "WARNING"), r"mod_sense='moderation'")

    def test_old_strata_rejected(self):
        self.edit("screening_log", "SYN-X1", theme_stratum="freedom_and_constraints")
        self.assertError(r"theme_stratum: 'freedom_and_constraints' not in")

    def test_stratum_must_be_in_dimensions(self):
        self.edit("screening_log", "SYN-X1", dimensions="player_driven_practices")
        self.assertError(r"theme_stratum 'possibilities_and_constraints' is not among dimensions")

    def test_dimensions_enum(self):
        self.edit("screening_log", "SYN-X1", dimensions="possibilities_and_constraints|freedom")
        self.assertError(r"dimensions: 'freedom' not in")

    def test_include_requires_verified_date(self):
        self.edit("screening_log", "SYN-X1", date_verification="estimated_from_id")
        self.assertError(r"requires thread_date verified on the page")

    def test_include_op_only_warns(self):
        self.edit("screening_log", "SYN-X1", reply_context="op_only")
        report = run_on(self.tmp)
        self.assertRegex(messages(report, "WARNING"), r"reply_context='op_only'")

    def test_v03_rows_still_valid(self):
        """Backward compatibility: drop every v0.4 column and the fixture must still pass."""
        for table, cols in (("screening_log", ["dimensions", "reply_context", "date_verification",
                                                "thread_type", "bias_note"]),
                            ("search_log", ["discovery_route"])):
            path = self.tmp / f"{table}.csv"
            with open(path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                header = [h for h in reader.fieldnames if h not in cols]
                rows = [{k: r[k] for k in header} for r in reader]
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=header)
                writer.writeheader()
                writer.writerows(rows)
        report = run_on(self.tmp)
        self.assertEqual(report.errors, [], messages(report))

    def test_gta_mixed_not_valid_for_minecraft(self):
        self.edit("screening_log", "SYN-X2", environment="GTA V mixed")
        self.assertError(r"environment 'GTA V mixed' does not belong to game 'Minecraft'")


class TestRepositoryFiles(unittest.TestCase):
    """The real repository (no data yet) must validate cleanly."""

    def test_repository_validates(self):
        report = vd.run(vd.default_paths(REPO_ROOT), vd.Report())
        self.assertEqual(report.errors, [], messages(report))

    def test_log_and_template_headers_match_schemas(self):
        targets = {
            "search_log": REPO_ROOT / "research" / "search_log.csv",
            "screening_log": REPO_ROOT / "research" / "screening_log.csv",
            "threads": REPO_ROOT / "schemas" / "templates" / "threads.csv",
            "comments": REPO_ROOT / "schemas" / "templates" / "comments.csv",
        }
        for name, path in targets.items():
            schema = json.loads((REPO_ROOT / "schemas" / f"{name}.schema.json").read_text())
            header, rows = vd.read_csv(path)
            self.assertEqual(header, [f["name"] for f in schema["fields"]], name)
            self.assertEqual(rows, [], f"{path} should be header-only until data is logged")

    def test_protocol_required_metadata_present(self):
        required = {
            "threads": ["thread_id", "game", "environment", "subreddit", "created_utc",
                        "retrieved_utc", "query", "theme_stratum", "selection_status",
                        "selection_reason", "access_method", "source_url"],
            "comments": ["comment_id", "thread_id", "parent_id", "created_utc", "body", "depth",
                         "coding_status", "human_codes", "agent_suggested_codes",
                         "review_status", "memo"],
        }
        for name, cols in required.items():
            schema = json.loads((REPO_ROOT / "schemas" / f"{name}.schema.json").read_text())
            self.assertTrue(set(cols) <= {f["name"] for f in schema["fields"]}, name)

    def test_codebook_markdown_lists_every_json_token(self):
        md = (REPO_ROOT / "research" / "codebook.md").read_text(encoding="utf-8")
        report = vd.Report()
        codebook = vd.validate_codebook(REPO_ROOT / "research" / "codebook.json", report)
        self.assertEqual(report.issues, [])
        for token in codebook.tokens:
            if "." in token:
                self.assertIn(f"`{token}`", md, token)
            else:
                self.assertRegex(md, rf"## {re.escape(token)}\.", token)


if __name__ == "__main__":
    unittest.main()
