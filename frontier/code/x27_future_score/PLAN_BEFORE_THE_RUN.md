Written on 23 Dec 2026, before the final run.

- Setup: `loop.py` as it is now. Three versions (default, quick, steps), 96 rounds, 30 new starting points (seeds 2000-2029).
- Why 96 rounds: in the 32-round pilot (10 starts), the version with the best score now stayed a good choice. The "steps" version was far
  behind on average, but in a few continuations it suddenly jumped. We want to know what happens if we look further ahead.
- What we report, whatever comes out: accuracy now and at the end for each version, `choose.py` for four ways of choosing, and the curves.
- No more changes to the setup after this run.
