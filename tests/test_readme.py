"""README claims (REQ-112)."""

import re
import subprocess
import sys

import pytest


@pytest.mark.req("REQ-112")
def test_readme_states_licence_disclosure_and_the_live_search_limit(root):
    body = (root / "README.md").read_text(encoding="utf-8")
    assert "MIT" in body
    assert "Built by directing Claude Code. No hand-written code." in body
    assert "NOT VERIFIED" in body and "live search" in body.lower()


@pytest.mark.req("REQ-112")
def test_readme_says_no_model_was_run_and_how_to_run_one(root):
    body = (root / "README.md").read_text(encoding="utf-8")
    assert "No model was run for v1.0" in body
    assert "own key" in body and "uv run python evals/run.py --generator" in body


@pytest.mark.req("REQ-112")
def test_readme_first_screen_output_is_what_the_command_prints(root):
    body = (root / "README.md").read_text(encoding="utf-8")
    shown = re.search(r"```console\n\$ .*?\\\n    (.*?)\n(.*?)\n```", body, re.S)
    done = subprocess.run(
        [sys.executable, str(root / "scripts" / "check_samples.py"), *shown.group(1).split()],
        capture_output=True, text=True, check=True,
    )
    assert shown.group(2) == done.stdout.rstrip()


@pytest.mark.req("REQ-112")
def test_readme_limits_table_is_the_one_in_the_spec(root):
    def table(path):
        body = (root / path).read_text(encoding="utf-8")
        return re.search(r"^\| Limit \|.*?(?=\n\n|\Z)", body, re.S | re.M).group(0)

    assert table("README.md") == table("docs/spec.md")


@pytest.mark.req("REQ-112")
def test_readme_example_pull_request_matches_portfolio_yml(root):
    url = re.search(r"example_pr_url: (\S+)", (root / "portfolio.yml").read_text()).group(1)
    assert f"]({url})" in (root / "README.md").read_text(encoding="utf-8")
