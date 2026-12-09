# Selected technical case studies

These are independent projects and public artifacts. Repository and PR ownership is not evidence that every line was written by one person. Work may involve AI assistance, collaborators and upstream open-source tools. The links below establish observable artifacts, not individual mastery, production certification or locally reproduced results.

## NAVI Core — verification and optional hash lookup

**Problem:** provide reusable verification workflows and inspect public release hashes without requiring a particular AI provider.

**Approach:** Python CLI and an opt-in public SHA-256 hash lookup. PR #36 adds offline tests and sanitized JSON evidence; unknown, stale or erroneous results fail closed.

**Evidence:** [README and setup](https://github.com/Neguchads/navi-core), [merged PR #36](https://github.com/Neguchads/navi-core/pull/36), [CI history](https://github.com/Neguchads/navi-core/actions).

**Inspect:** [Python implementation](https://github.com/Neguchads/navi-core/blob/main/navi_core/autoverify.py) · [Test cases](https://github.com/Neguchads/navi-core/blob/main/tests/test_autoverify.py) (introduced by PR #36).

**Limits:** the PR reports offline tests only for this initial slice, not a real service lookup or release certification. A matching public hash is not a safety guarantee.

## Dawn of Sorrow — community release engineering

**Problem:** distribute an experimental native PC port with traceable dependency notices and repeatable delivery.

**Approach:** use upstream [ndsrecomp](https://github.com/RetroPortingToolKit/ndsrecomp); PR #96 stages dependency notices, checks the required notice set for future draft uploads and adds release-staging regression coverage.

**Evidence:** [v1.4.1 release](https://github.com/Neguchads/cdos-nintendods-recomp/releases/tag/v1.4.1), [merged PR #96 — dependency notices](https://github.com/Neguchads/cdos-nintendods-recomp/pull/96), [merged PR #98 — automation](https://github.com/Neguchads/cdos-nintendods-recomp/pull/98).

**Limits:** PR #96 does not change the existing v1.4.1 archive or checksum, and records remaining corresponding-source and binary-provenance review. The port is unofficial and experimental; no proprietary game data should be distributed.

## CHAD Standard Recomp — manifest validation

**Problem:** different game engineering projects need consistent build, release, testing and provenance contracts.

**Approach:** a draft specification, JSON schema, CLI validator and example manifest.

**Evidence:** [standard](https://github.com/Neguchads/chad-recomp/blob/main/docs/STANDARD.md), [README and quick start](https://github.com/Neguchads/chad-recomp), [merged PR #7](https://github.com/Neguchads/chad-recomp/pull/7).

**Limits:** draft standard, not an emulator or binary translator. PR #7 adds draft governance material and is not proof of platform-wide adoption or certification.

## Starlight BI — application prototype

**Problem:** explore configurable visual dashboards for data.

**Approach:** React and TypeScript application with editable layout, charts and local persistence, developed with AI assistance.

**Evidence:** [source, documented features and setup](https://github.com/Neguchads/starlight-bi).

**Limits:** no independent benchmark, deployment or browser test was verified for this case study. Add a reproducible demo, a small tested feature and a description of individual contribution before claiming proficiency.

## Next review

For each case, record a specific independently explained contribution, observed test results, AI assistance and limitations. Do not invent those details. Keep private notes and any organizational data outside public repositories.
