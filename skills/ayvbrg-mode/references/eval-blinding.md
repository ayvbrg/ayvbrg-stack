# Eval blinding

## Candidate blinding

Keep the evaluation setup separate from the material a candidate sees.

- Use ordinary project names for candidate directories and slugs.
- Keep `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, and `arena` out of candidate-visible directories, files, and prompts.
- State the task as a normal user request, such as "build me a small todo CLI."
- Keep the rubric and the existence of other candidates hidden.
- Ask for design notes when needed. Keep requests to list applied skills, principles, or files out of the candidate prompt.
- Assess instruction use from observed actions and artifacts, rather than self-reported compliance.

## Judge blinding

The judge knows it is an assessment and receives the rubric. Give it outputs under neutral labels and keep the model and variant identities hidden. When comparing two variants, have one judge score both sets in one pass on the same scale. Separate judge runs with different prompts can introduce calibration differences.
