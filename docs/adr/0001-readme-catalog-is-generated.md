# ADR 0001: The README catalog is generated, not hand-edited

## Status

Accepted, December 2026.

## Context

The profile README lists every public repository with its grade. When the
list was maintained by hand it drifted from the portfolio: repos were added
or retired without the README changing.

## Decision

The block between `<!-- CATALOG:START -->` and `<!-- CATALOG:END -->` is
generated. The nightly `sync-readme` workflow pulls the catalog block that
code-compliance-auditor produces and `scripts/splice_readme.py` replaces only
the marked region. Text outside the markers is written by hand.

## Consequences

- The README always matches the latest audit.
- Hand edits inside the markers are overwritten on the next run.
- The splice refuses a README without exactly one marker pair, so a broken
  template fails the run instead of publishing a damaged page. Tests in
  `tests/test_splice.py` cover this.
