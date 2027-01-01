# Contributing

Use Python 3.10 or newer. The calculator and tests use the standard library. From the repository root, run both commands.

~~~sh
python -m unittest discover -s skills/software-project-pricing/scripts -v
python skills/software-project-pricing/scripts/price_project.py skills/software-project-pricing/examples/dashboard.json --json
~~~

The dashboard example should show a 6,000 USD target and a 300 USD loss at the counteroffer if the full reserve is spent. Installer tests use temporary home folders.

## Propose a change

1. Open an issue with the decision a user needs to make. Use synthetic inputs and show expected and actual results.
2. Branch from main. Keep calculation logic in price_project.py and prompts in the relevant skill. Preserve the Claude Code and Codex entry points.
3. For a calculator fix, include a failing example and a regression test. Update the estimate guide for changed fields. Check both Markdown and JSON output.
4. For a workflow change, test a brief, a discount request and an unrelated coding task. Check that no private figures appear in client copy and the coding task stays focused.
5. Submit a pull request with your test command, outcome and any compatibility impact. Exclude client data and credentials from files, screenshots and logs.

## Areas for future work

- Currency-specific payment precision with fixtures for zero- and three-decimal currencies.
- A versioned JSON schema and migration tests for saved estimates.
- Multilingual client templates reviewed by native speakers.
- An optional comparison report using actual hours from completed projects.

Discuss changes to the estimate format or new dependencies before developing a large patch.
