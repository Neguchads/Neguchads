# Profile governance

Scope: the public `Neguchads/Neguchads` profile repository. Other projects retain their own policies, licenses and maintainers.

- Keep `main` as the reviewed publication branch; use `development` for integration. Promote through a pull request after review, CI and human visual inspection. Never force-push shared branches.
- Preserve the canonical showcase registry, upstream attribution, community links, bilingual parity and generated dashboard ownership. Do not hand-edit generated snapshots.
- English is canonical; maintain the Brazilian Portuguese translation when changing profile content.
- Separate actual project capabilities, experimental work and research candidates. No invented completion percentages, credentials or affiliations.
- Prefer local static SVGs, accessible text, open-source tools and reproducible workflows. Evaluate licenses before reuse; never publish private project details or personal planning records.
- Keep [roadmap](docs/ROADMAP.md) and [handoff](docs/HANDOFF.md) updated with scope, acceptance evidence and outstanding review.
- Any changes to account settings, pinned repositories, permissions, licensing or publication policy require explicit owner review. This document proposes repository practices; it does not enforce branch protection or replace existing project policies.

See [manifesto](MANIFESTO.md) and [NAVI pilot](docs/NAVI_PILOT.md).

## Public biography privacy

Do not disclose employer names, workplace identifiers, internal activities, corporate data or affiliations in public profile materials. Only generic industrial experience and independent personal projects may be described. This restriction applies to README variants, visual assets, documentation, account metadata and public change descriptions.

Public landing pages should use a short biography, at most four featured cards and direct evidence links. Keep detailed project catalogs and diagrams in the bilingual PORTFOLIO documents. The optional local `PROFILE_RESTRICTED_TERMS` environment variable supplies comma-separated private exclusion terms to regression tests; never commit its values or print matches. Exceptional owner-authorized privacy remediation may replace only the affected unpublished integration branch with a verified lease; never rewrite main.
