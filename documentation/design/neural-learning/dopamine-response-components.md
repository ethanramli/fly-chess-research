# Volume 2, The Classroom: Can two response speeds make the teaching signal dependable?

Before connecting this component to the learner, check an existing signed path from output cells to dopamine cells. Use that path only if it can supply the feedback the source model needs. The filter described here is a numerical component that still needs an integration test.

## Why the first approach failed

Starting at gain 0.3, counting the same activity period as 1, 10 or 100 separate events gave 0.26065, 0.95990 and 0.99600. Sampling frequency changed the direction of learning. Keep the event model for isolated events and use this filter for sustained activity. [Saved counterexample](../../../archive/early-development/research/reports/plasticity-timing-candidate-2026-10-09/event-sampling.json)

## How the filter works

Two responses follow the same nonnegative dopamine rate `r`. The fast response `s` changes sooner than the slow response `l`. After a pulse, fast 0.1 and slow 0.3 give a strengthening signal of 0.2. At steady input the difference is zero.

`ds/dt=(r-s)/tauShort; dl/dt=(r-l)/tauLong; factor=l-s`

Use the exact constant-input update `xNext = x + (r-x)*(1-exp(-dt/tau))`. Require positive time constants and a shorter value for the fast response. To match a discrete source coefficient `1-1/tau`, use `tauContinuous=-dtReference/log(1-1/tauDiscrete)` when `tauDiscrete>1`. Model time has no seconds calibration.

The authors’ code uses two rates. Printed equations 35/36 show a shared rate. FlyChess uses continuous time with two rates and measures software states. [Primary article](https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-75611-v1.xml) · [Authors’ code](https://github.com/InsectRobotics/IncentiveCircuit/blob/1610c80072fe8bb59bd397e7a61f716393a509b9/src/incentive/handler.py)

## Next check

If the signed path is available, freeze a bounded plan to integrate the varying change signal. Compare time steps on the complete update. Check whether the signal changes overlapping cues and whether earlier choices survive subsequent lessons. The [original component record](https://github.com/ethanramli/fly-chess-research/blob/before-cleanup-2026-11-24/documentation/design/neural-learning/dopamine-response-components.md) keeps the source access, license and fixture details.
