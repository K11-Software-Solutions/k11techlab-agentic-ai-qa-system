# 7. How Human-in-the-Loop Review Controls High-Risk Runs

Human-in-the-loop control is a reliability feature, not a fallback for weak automation.

## Trigger condition

The main pipeline pauses before specialist testing when the risk score is at least 0.85.

## Pause and resume mechanics

At the gate:

1. Pipeline stores checkpointed state.
2. Execution interrupts at review node.
3. Reviewer approves or rejects through API or Slack command.
4. Graph resumes from checkpoint with decision metadata.

Approval lets the run continue to specialist testing. Rejection ends the run with a rejection report. See [the reviewer walkthrough](../review-a-pr.md#handle-a-review-request).

This ensures no state is lost while awaiting review.

## Decision payload

A review decision should include:

- run_id
- approve or reject
- reviewer identity
- optional comment and rationale

These fields become audit evidence.

## Governance benefits

HITL provides:

- accountability for high-risk merges
- explicit exception handling
- traceable decision history for compliance

It also reduces overconfidence in automated verdicts.

## Designing reviewer experience

A good reviewer payload includes:

- top risk factors
- critical defects summary
- links to detailed evidence
- clear approve and reject actions

Short, actionable prompts reduce cycle time.

## Failure and timeout scenarios

If review is delayed, your environment policy should define:

- auto-expiry behavior
- escalation path
- default merge posture

In regulated environments, default posture should remain fail closed.

Next: [Chapter 8](../part3/08-configuration.md)
