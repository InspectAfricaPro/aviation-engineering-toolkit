from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"


def test_workflows_parse_as_yaml():
    for workflow in WORKFLOWS.glob("*.yml"):
        yaml.safe_load(workflow.read_text())


def test_community_workflow_has_issue_only_permissions():
    workflow = yaml.load(
        (WORKFLOWS / "community.yml").read_text(),
        Loader=yaml.BaseLoader,
    )

    assert "issues" in workflow["on"]
    assert "pull_request_target" not in workflow["on"]
    assert workflow["permissions"] == {"issues": "write"}


def test_community_actions_are_commit_pinned():
    workflow = (WORKFLOWS / "community.yml").read_text()

    assert "actions/github-script@" in workflow
    assert "@v8" not in workflow
    assert "@main" not in workflow


def test_stale_workflow_does_not_close_items():
    workflow = yaml.load(
        (WORKFLOWS / "stale.yml").read_text(),
        Loader=yaml.BaseLoader,
    )
    stale_step = workflow["jobs"]["stale"]["steps"][0]
    options = stale_step["with"]

    assert options["days-before-close"] == "-1"
    assert options["exempt-issue-labels"]
    assert options["exempt-pr-labels"]
