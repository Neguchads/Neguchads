# Selected technical case studies

These are independent projects and public artifacts. Repository and PR ownership is not evidence that every line was written by one person. Work may involve AI assistance, collaborators and upstream open-source tools. The links below establish observable artifacts, not individual mastery, production certification or locally reproduced results.

## NAVI Core — verification and optional hash lookup

**Problem:** provide reusable verification workflows and inspect public release hashes without requiring a particular AI provider.

**Approach:** Python CLI, documented verification profiles and an opt-in public hash lookup.

**Evidence:** [README and setup](https://github.com/Neguchads/navi-core), [merged PR #36](https://github.com/Neguchads/navi-core/pull/36), [CI history](https://github.com/Neguchads/navi-core/actions).

**Limits:** development preview; public hash lookup does not certify safety. Reproduce CLI behavior and explain one test and threat boundary before presenting at interview.

## Dawn of Sorrow — community release engineering

**Problem:** distribute an experimental native PC port with traceable dependency notices and repeatable delivery.

**Approach:** use upstream [ndsrecomp](https://github.com/RetroPortingToolKit/ndsrecomp); maintain project release workflows and dependency license notices.

**Evidence:** [v1.4.1 release](https://github.com/Neguchads/cdos-nintendods-recomp/releases/tag/v1.4.1), [merged PR #96 — dependency notices](https://github.com/Neguchads/cdos-nintendods-recomp/pull/96), [merged PR #98 — automation](https://github.com/Neguchads/cdos-nintendods-recomp/pull/98).

**Limits:** unofficial experimental project; no proprietary game data should be distributed. Performance and compatibility require representative user testing.

## CHAD Standard Recomp — manifest validation

**Problem:** different game engineering projects need consistent build, release, testing and provenance contracts.

**Approach:** a draft specification, JSON schema, CLI validator and example manifest.

**Evidence:** [standard](https://github.com/Neguchads/chad-recomp/blob/main/docs/STANDARD.md), [README and quick start](https://github.com/Neguchads/chad-recomp), [merged PR #7](https://github.com/Neguchads/chad-recomp/pull/7).

**Limits:** draft standard, not an emulator or binary translator. Run the validator against a valid and invalid example before discussing implementation.

## Starlight BI — application prototype

**Problem:** explore configurable visual dashboards for data.

**Approach:** React and TypeScript application with editable layout, charts and local persistence, developed with AI assistance.

**Evidence:** [source, documented features and setup](https://github.com/Neguchads/starlight-bi).

**Limits:** no independent benchmark, deployment or browser test was verified for this case study. Add a reproducible demo, a small tested feature and a description of individual contribution before claiming proficiency.

## Next review

For each case, record a specific independently explained contribution, observed test results, AI assistance and limitations. Do not invent those details. Keep private notes and any organizational data outside public repositories.
