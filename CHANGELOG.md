# Changelog

## 2026-12-30

### Changed
- Technology and standards lists match what the repositories use.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.

### Removed
- Open source contributions section. Its only entry, ossf/cve-bin-tool #5856, was
  closed as a duplicate of #5717 and did not merge.

## 2026-12-13

### Added
- CODEOWNERS, a security policy, and tests for the README splice, run in CI.
- ADR 0001: the README catalog is generated.
- CONTRIBUTING guide.

### Changed
- The nightly sync commits as the GitHub Actions bot.
- `.gitignore` covers Python caches and `.env` files.

### Removed
- Python cache files committed by mistake.
