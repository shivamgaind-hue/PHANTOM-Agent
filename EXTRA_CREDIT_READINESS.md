# COMS4995 extra-credit readiness

This candidate provides a repo-scoped skill, an installable offline CLI/API, synthetic end-to-end demonstration, structured output, Markdown reporting, and tests. It is independent from PHANTOM (EECS4764E). The source has no hardware collection, fusion, or new calibration work.

Before submission or public release:

1. Confirm the current COMS4995 rubric, deadline and submission format with course staff. The stated prior encouragement is not confirmation of credit.
2. Demonstrate skill discovery and execution in the actual submission agent host. The bundled skill validator checks the entry point; integration tests check the commands. Neither proves host discovery or implicit selection.
3. Select and add a code license covering the first-party files, confirm redistribution rights and attribution, then approve any public remote or release. Keep restricted data and weights out.
4. Prepare a short demonstration using the synthetic workflow and its clearly labeled output. Add a real example only if permission and input compatibility are verified.
5. For each release, run tests from a clean archive, verify the wheel/CLI, validate the skill, inspect staged and historical files, and use a local version tag and source archive after review. Distribution remains a separate approval.

The initial integration run found a filename collision between threshold model JSON and result JSON. It was fixed by giving result files distinct names and adding a CLI reload assertion. No historical result was replaced.
