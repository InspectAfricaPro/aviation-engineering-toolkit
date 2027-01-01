# Release Checklist

Use this checklist for a proposed release candidate. It does not authorize
publishing or uploading artifacts.

## Before tagging

- [ ] Update `CHANGELOG.md`.
- [ ] Confirm `pyproject.toml` and `__version__` match.
- [ ] Confirm the release has a reviewed public API impact.
- [ ] Run tests, Ruff, compilation, coverage, documentation, and builds.
- [ ] Review source and wheel contents.
- [ ] Run Twine metadata checks.
- [ ] Test wheel and source-distribution installation.
- [ ] Confirm no credentials or confidential data are included.

## Tag and validation

- [ ] Create an annotated `v<version>` tag only after approval.
- [ ] Confirm release validation workflow passes.
- [ ] Download artifacts for review.
- [ ] Record the exact commit and artifact hashes.

## Publishing

- [ ] Obtain explicit approval before PyPI upload.
- [ ] Obtain explicit approval before GitHub release creation.
- [ ] Verify credentials and trusted-publishing configuration independently.
- [ ] Publish only after all release checks pass.
