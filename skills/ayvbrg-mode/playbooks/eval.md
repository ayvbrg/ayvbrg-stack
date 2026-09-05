# Eval

Evaluate a skill, instruction structure, or prompt change before you adopt it. You own the comparison, candidate runs, evidence review, and recommendation.

## Define the comparison

State the variants and the behavior that counts as success. Write three to six concrete criteria for the judge and keep them hidden from candidates. Choose one candidate model and reasoning level for all variants. Keep the task prompt, starting code, inputs, tools, and environment equivalent across runs. Change only the skill, instruction structure, or prompt under comparison. For a prompt comparison, keep the task itself fixed while varying its wording. Record the delegate specification and required runs per variant before dispatch, with at least one completed run for each variant. Use [Delegate roles](../references/delegates.md) to resolve models and dispatch.

## Run the candidates

Prepare isolated working directories with each variant and the context a normal task would provide. Write a task prompt that reads like a normal user request. Before dispatch, apply [Candidate blinding](../references/eval-blinding.md#candidate-blinding) to the prompts and environments.

Follow [Arena's fan-out stage](../../arena/SKILL.md#fan-out) with the fixed delegate specification and task setup. Use the same prompt for every run unless the prompt is the variable under comparison. Record failed runs as dropouts. If any variant falls below its required completed runs, report the comparison as incomplete.

## Judge the outputs

Keep candidate outputs separate for assessment. Use [Arena's selection stage](../../arena/SKILL.md#select) to dispatch one read-only judge from a different model family than the candidates. Apply [Judge blinding](../references/eval-blinding.md#judge-blinding). The judge scores all outputs in one pass against the same rubric. Read every candidate output yourself and assess it against that rubric.

## Check the evidence

Use candidate tool output already available in the session and inspect the resulting artifacts. Assess instruction use from observed actions and code, rather than the candidate's claims. Mark file reads you cannot verify as unknown. If the user explicitly requests recall or a history search, read the [transcript rule](../../../rules/transcripts.md) before retrieving transcripts.

When your assessment differs from the judge's, identify the disputed criterion. Check both assessments against the candidate's output and explain any unresolved disagreement.

## Recommend whether to adopt the change

Return the variants, fixed model and reasoning level, rubric, per-candidate findings, dropouts, judge's verdict, and your synthesis. Recommend whether to adopt the change and identify any evidence gaps that limit the recommendation. Limit conclusions to the tasks and runs observed. One run per variant cannot establish reliability across repeated runs. The evaluation is complete when the required runs and reviews support a recommendation, or you report why the comparison remains incomplete. Adopting the change is a separate action.
