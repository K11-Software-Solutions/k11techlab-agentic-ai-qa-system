# Review your first pull request

Use this walkthrough in a test repository connected to an authorized deployment. It takes you from opening a pull request to reviewing the pipeline's recommendation. For service setup and endpoints, follow [the installation chapter](part1/03-setup.md).

## Start and identify the run

1. Make a small, reversible change with a test for the behavior it affects. Open a pull request in the connected test repository.
2. Confirm that the webhook accepted the pull request and record the `run_id`. Keep it with the repository, pull request number, and commit SHA in your team's review record. A push to the pull request starts a new run, so compare the run with the latest commit before deciding.
3. Ask your operator for the status response or use your deployment's status view. The response includes `verdict`, `eval_passed`, `defect_count`, and `error_count`. An accepted delivery acknowledges the start of the run. A missing verdict can mean the run is still working, waiting for review, stopped, or failed before reporting.

See [run monitoring](part3/09-running.md) and the [status endpoint reference](appendix/b-api.md) for the details your deployment exposes.

## Handle a review request

The main graph pauses before specialist testing when the risk score is at least 0.85. If your deployment sends a review notification, match its run ID and pull request to your review record. Read the risk factors and confirm the proposed test scope before responding.

- **Approve testing** through your team's review channel when the planned testing can proceed. The same run resumes from its checkpoint. Review the completed evidence before deciding whether to merge.
- **Reject the run** with a reason when the scope or environment needs to change. The pipeline ends with a rejection report. Follow your team's process for revising the change and obtaining a new run.

See [Human-in-the-loop review](part2/07-hitl.md) for the approval and rejection flow.

## Read the result

Open the summary and any available per-agent reports. Check the tests that ran, which agents produced errors, and what the findings mean for the current change. The Phase 3 verdict and `eval_passed` are separate fields.

| Example evidence | Review action |
| --- | --- |
| `PASS`, 24 of 24 tests passed, and the expected checks ran | Read the check coverage and report evaluation, then apply your normal merge requirements. |
| `PASS`, zero tests executed, and the reason is `agent_execution_failed_low_risk` | Treat the test evidence as incomplete. Ask the operator to restore the affected service and rerun the checks. |
| `NEEDS_REVIEW` with a high-severity finding | Assign an owner to confirm the finding and decide on remediation. Keep the change out of automatic merge. |
| `FAIL`, a failed report evaluation, or a missing result | Use the failure reason or agent errors to decide what to fix. Get a complete result for the latest commit before relying on the pipeline. |

Before closing the review, record the run ID, commit SHA, evidence reviewed, and any human decision or follow-up. GitHub merge enforcement depends on your repository's configured rules.

Next, see [Read verdicts and audit trails](part3/10-output.md) or [Troubleshoot a run](part4/13-troubleshooting.md).
