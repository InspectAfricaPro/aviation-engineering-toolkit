# Issue Triage Guide

## Intake

When a new issue is opened:

1. confirm the report or request is within project scope;
2. remove sensitive or confidential information;
3. request missing units, inputs, assumptions, or reproduction steps;
4. apply a scoped label; and
5. identify whether it is suitable for a contributor.

## Contributor readiness

An issue is ready for contribution when it includes:

- a specific outcome;
- acceptance criteria;
- relevant files or starting points;
- engineering assumptions and limitations;
- test expectations; and
- no confidential or proprietary data.

## Response expectations

Maintainer responses are handled on a best-effort basis. High-impact security
reports follow the repository [security policy](https://github.com/salehmahamathissene/aviation-engineering-toolkit/security/policy); engineering defects and feature
requests use the normal issue workflow.

## Ownership

A contributor should comment before substantial work begins. Assignment is
maintainer-managed and can be reassigned if work becomes inactive or scope
changes.

## Community automation

First issue and pull-request contributions receive an automated welcome
message. Inactive items are marked `stale` after 60 days for maintainer review
but are not automatically closed.

Workflow actions are pinned to reviewed commit SHAs. Issue welcome automation
uses `issues` events only; pull-request content is not executed or trusted by
community automation.

Maintainers can apply `blocked`, `security`, or `needs maintainer` to exempt
an item from inactive-review automation. Workflow changes require maintainer
review and passing policy tests.

Maintainers should use the repository
[maintainer triage checklist](https://github.com/salehmahamathissene/aviation-engineering-toolkit/blob/main/.github/MAINTAINER_TRIAGE.md)
before enabling or changing community automation.
