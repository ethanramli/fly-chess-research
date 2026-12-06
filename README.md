# FlyChess

**Can a simple organism achieve reasoning?** FlyChess tests part of that question with a computer model built from the released wiring map of a fruit fly. The model starts without trained weights. A chess program shows it positions and reads its activity to score legal moves. A separate teacher checks what happened after a move and supplies verified feedback. The experiment asks whether the model can use that experience on unfamiliar boards and change its choice when the consequence changes.

The first lessons use puzzles with consequences that can be checked exactly. Later tests ask whether the model can combine ideas it learned separately. Transfer within chess answers a bounded question about the model. The long-term playing target is 2000 Elo with a style shaped by the model's learning. [Current status](documentation/current-status.md) · [Research goals](documentation/design/research-goals/README.md) · [Researcher's vision](research/project/researcher_vision_2026-10-01.md)

## Run it yourself

Install Git and Node.js 22 or newer. From the repository root, run:

```sh
npm ci
npm run fetch:graph
npm run play
```

Open the address printed by the server, usually `http://127.0.0.1:4173`. The demo uses the untrained model to score one move ahead. Run `npm test` to test the software. See the [check guide](.github/scripts/README.md) for repository validation. Research runs follow their approved plans and registrations. [Code guide](.codebase/README.md) · [Research instructions](AGENTS.md)

## Repository map

<!-- directory-map -->
| Directory | What it holds |
| --- | --- |
| [`documentation/`](documentation/README.md) | Current status, past decisions, experiment plans and writing notes. |
| [`research/`](research/README.md) | Results, source notes, five-volume chapter plans, project records and outreach. |
| [`.codebase/`](.codebase/README.md) | Simulator, chess tools, runners and tests. |
| [`python actions/`](python%20actions/README.md) | Registered commands for long runs and their checks. |
| [`archive/`](archive/README.md) | Earlier experiments, frozen sources and retired actions. |
| [`.agents/`](.agents/) | Repository skills, including [README Maestro](.agents/skills/readme-maestro/SKILL.md). |
| [`.github/`](.github/) | [Repository checks](.github/scripts/README.md) and their [workflow](.github/workflows/checks.yml). |
| [`.vscode/`](.vscode/) | Editor settings for large changes. |
<!-- /directory-map -->

The researcher leaves decisions for agents in [`heyclaude.md`](heyclaude.md). The [heartbeat](documentation/heartbeat.md) answers them and reports running work every 2 hours.
