# Search and teacher feedback

Use these plans to choose how the model explores moves and how the teacher checks a consequence. For example, the proof replay checks a search result before it becomes a teaching record. [Completed checks](../../../research/reports/search-and-feedback-checks/README.md)

This topic covers how FlyChess investigates candidate moves and how a teacher supplies verified consequences. Read [Forcing investigation and positional learning](forcing-and-positional-curriculum.md) first for the overall proposal. Bounded investigation uses a separate board; teacher evidence is distinct from learned neural evaluation, and unknown outcomes produce no teaching event.

- [Teacher replay clips: independently verified consequence contexts](consequence-clips.md)
- [Fixed-budget sequence replay: planning mechanism tested; neural effect unknown](fixed-budget-sequence-replay.md)
- [Teacher feedback: verified consequences after commitment](consequence-feedback.md)
- [Teacher explanations: captures, concessions and verified payoff](line-explanations.md)
- [Verified contrastive choice feedback](contrastive-choice-feedback.md)
- [Monte Carlo investigation: bounded search and consequence traces](monte-carlo-traces.md)
- [Delta-focused candidate generation](delta-forcing-candidate-generation.md)
- [Forcing investigation and positional learning: principles and implementation proposal](forcing-and-positional-curriculum.md)

[Current status](../../current-status.md) · [All design topics](../README.md)

- [Licensed strong-fly search comparison and validation](licensed-strong-fly-search.md)
