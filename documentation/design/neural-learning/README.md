# Neural learning and memory experiments

Read [the first association checks](gamma4-association-tests.md) to see how the project tests a learned choice before trying chess. This folder holds plans. Each linked report owns the measurements.

## Learn a choice and change it

- [First association checks](gamma4-association-tests.md) asks whether feedback teaches a choice and can change it.
- [Gamma4-based rule](gamma4-plasticity.md) describes the connection changes tested in a small model.
- [Reading a choice](mbon-choice.md) explains how the model turns activity into one answer.
- [Positive feedback](positive-feedback.md) compares equal practice with and without a useful teaching signal.
- [Restoring weak connections](recovery-comparison.md) tests learning, waiting and changing the answer with matched lessons.
- [Learned history](g0-reversal-history-diagnostic.md) compares keeping earlier memory with restoring the original state.
- [Curriculum prerequisite](curriculum-g0-assay.md) tests whether the teaching system can replay and recover a controlled association.
- [Why the old answer persists](reversal-mechanism.md) describes the recovery candidate and links its fixed-association result.
- [Where forgetting starts](compartment-memory-diagnostics.md) tests input overlap, connection recovery and how choices are read out.

## Change only the active connections

- [Timing after a choice](delayed-reversal-credit.md) asks whether a later teaching signal reaches the right connections.
- [Strengthening and weakening](bidirectional-plasticity-without-freezing.md) proposes both directions of change without permanently locking old memory.
- [Discrete events](local-event-timing-candidate.md) checks whether a rule agrees when one event spans several time steps.
- [Short and long feedback responses](dopamine-response-components.md) describes separate responses to sustained dopamine signals.
- [Continuous timing rule](rate-timing-plasticity-candidate.md) applies those signals to selected connections.
- [Full lesson receiver](rate-timing-memory.md) checks replaying a whole activity frame with memory enabled or disabled.
- [Protecting inactive lessons](conditional-retention-without-freezing.md) checks when overlapping activity makes protection fail.

## Read activity and test memory

- [Reading individual output cells](neuron-reader.md) specifies how to observe legal moves without changing memory.
- [Checking the eyes and reader](overnight-eyes-reader-repair-goal.md) describes the paired sign and input checks.
- [Memory interference](memory-interference.md) compares keeping earlier answers, learning new ones and changing one answer.
- [Long-term memory comparison](long-term-memory.md) compares a separate memory with a lookup-only control during choices.
- [Engineered memory test](engineered-memory-test.md) gives the versions and comparisons for a separate store.
- [Learning on existing fly connections](fly-connections-memory.md) describes the first memory pipeline and its controls.
- [Three-board feedback test](three-board-feedback-test-2026-11-14.md) compares ordinary and quiet, rescaled activity before any larger run.
- [Replay diary](replay-diary-memory-design-2026-11-17.md) gives the approved memory design. The Stage 1 code was reverted.

[Current status](../../current-status.md) · [All design topics](../README.md) · [First memory reports](../../../research/reports/README.md)
