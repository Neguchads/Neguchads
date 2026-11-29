# Engineering technology registry

This profile registry is an editorial map of the existing portfolio and current research directions. It is not a dependency inventory, proficiency certification or proof of production adoption. Existing stack entries are retained from the profile. For authoritative versions, licenses and support, consult each repository and exact reviewed revision.

## Existing foundations and active engineering

| Technology / practice | Scope and evidence |
| --- | --- |
| Native C/C++, Python, CMake, Ninja, LLVM/Clang, SDL3, Dear ImGui, D3D12, Vulkan, Godot | Existing profile stack; game-specific support varies. |
| JavaScript, TypeScript, React, Node.js, HTML, CSS, SVG, Canvas 2D | Existing profile and web/portfolio foundations; [Homepage](https://github.com/Neguchads/navi-githomepage), [Universe](UNIVERSE.md). |
| Codex, Ollama, ComfyUI, PowerShell | Existing profile tools; provider-independent engineering direction. |
| Git, Actions, CodeQL, Playwright, Vitest, Hypothesis | Existing profile quality stack; native checks differ by project. |
| JSON Schema, Graphify, offline HTML, NEF | [NAVI Core](https://github.com/Neguchads/navi-core), [NAVI Graphify](https://github.com/Neguchads/navi-graphify), [project view candidate](https://github.com/Neguchads/navi-core/pull/41). |
| CHAD CSR, Feature Assurance, Engineering Review, Dependabot, ADR/C4/AGENTS.md/Diátaxis/Changelog | [CHAD governance #6](https://github.com/Neguchads/chad-recomp/issues/6), [candidate PR #8](https://github.com/Neguchads/chad-recomp/pull/8); not universal adoption or branch enforcement. |
| RecompLauncher SDK, release evidence, SHA-256, named inputs | [SDK](https://recomplauncher.com/sdk), [CHAD #9](https://github.com/Neguchads/chad-recomp/issues/9), [CDOS guide](https://github.com/Neguchads/cdos-nintendods-recomp/blob/main/docs/RECOMPLAUNCHER.md), [CSOTN #11](https://github.com/Neguchads/csotn-saturn-recomp/issues/11), [CCOD #22](https://github.com/Neguchads/ccod-xbox-recomp/issues/22). Manifest presence is not runtime verification. |

## Research candidates (not deployed or mandatory)

| Layer | Candidate references |
| --- | --- |
| Declarative / generative UI | [A2UI](https://github.com/a2ui-project/a2ui), [JSON Render](https://github.com/vercel-labs/json-render), [AG-UI](https://github.com/ag-ui-protocol/ag-ui), [CopilotKit](https://github.com/CopilotKit/CopilotKit), [Vercel AI SDK](https://github.com/vercel/ai), [MCP](https://modelcontextprotocol.io/) |
| Design system | [Tailwind CSS](https://tailwindcss.com/), [shadcn/ui](https://ui.shadcn.com/), [Lucide](https://lucide.dev/) |
| State and interaction | [Zustand](https://zustand.docs.pmnd.rs/), [dnd kit](https://dndkit.com/), [React Grid Layout](https://github.com/react-grid-layout/react-grid-layout), [Motion](https://motion.dev/), [Zod](https://zod.dev/) |
| Graphs and visualizations | [Mermaid](https://mermaid.js.org/), [React Flow](https://reactflow.dev/), [Apache ECharts](https://echarts.apache.org/), [D3.js](https://d3js.org/), [Cytoscape.js](https://js.cytoscape.org/), [Monaco Editor](https://microsoft.github.io/monaco-editor/) |
| Documentation references | [ADR](https://github.com/architecture-decision-record/architecture-decision-record), [C4](https://c4model.com/), [AGENTS.md](https://agents.md/), [JSON Schema](https://json-schema.org/docs), [Diátaxis](https://diataxis.fr/), [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) |

## Adoption principles

Reuse existing public snapshot, SVG/Canvas renderer and single publisher. Evaluate each candidate's license, provenance, security, accessibility, maintenance and actual need before installation. Use a closed component catalog, validated data bindings, deterministic defaults and optional AI; never execute arbitrary generated code. Keep private engineering records separate from public exports. Do not add a browser or React dependency to native game runtimes merely to display metrics. No new dependency or publication is authorized by this profile update.

Tracking: [NAVI #40](https://github.com/Neguchads/navi-core/issues/40), [CHAD #6](https://github.com/Neguchads/chad-recomp/issues/6), [CHAD #9](https://github.com/Neguchads/chad-recomp/issues/9).
