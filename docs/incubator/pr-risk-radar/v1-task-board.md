# PR Risk Radar for AI Apps - v1 Task Board

## Product objective

Build a CI-ready risk gate that scores pull requests for AI-specific release risk and publishes explainable evidence to pull requests and check runs.

## Definition of done for v1

- Pull request webhook accepted and processed end-to-end.
- Risk score computed in range 0.00 to 1.00 with transparent factor breakdown.
- Risk action policy applied: pass, warning, review-required, block.
- Pull request comment and check run posted with actionable evidence.
- JSON artifact emitted for audit trail.
- Quickstart demo runs in less than 10 minutes.

## Suggested milestone timeline

- Milestone 1 (Days 1 to 4): Intake + rule detection.
- Milestone 2 (Days 5 to 8): Scoring + policy actions.
- Milestone 3 (Days 9 to 11): Integrations + reporting.
- Milestone 4 (Days 12 to 14): Hardening + launch.

## Issue list

### ISSUE-001: Repository scaffold and service bootstrap

Owner: Platform
Priority: P0
Estimate: 1 day

Acceptance criteria:

- Service starts locally with one command.
- Config file is loaded from project root and environment overrides work.
- Health endpoint returns service version and dependency status.

Deliverables:

- src/app bootstrap
- pyproject and dependency lock
- base lint and test workflow

### ISSUE-002: GitHub webhook ingestion

Owner: Backend
Priority: P0
Estimate: 1 day

Acceptance criteria:

- pull_request opened, synchronize, and reopened events are accepted.
- Signature validation is enforced when secret is configured.
- Non-target events are acknowledged and ignored.

Deliverables:

- webhook route
- payload parser
- event filter tests

### ISSUE-003: Pull request context collector

Owner: Backend
Priority: P0
Estimate: 1 day

Acceptance criteria:

- Service fetches changed files, patch hunks, and key metadata.
- Large diffs are chunked with deterministic ordering.
- Missing permissions produce clear error events.

Deliverables:

- GitHub adapter
- context model
- retry and timeout policy

### ISSUE-004: Rule engine v1

Owner: AI QA
Priority: P0
Estimate: 2 days

Acceptance criteria:

- Rules detect the eight v1 risk classes.
- Each rule returns confidence, evidence paths, and explanation text.
- Rule outputs are deterministic for same input.

Deliverables:

- rule interface
- rules folder with eight detectors
- detector unit tests with fixture diffs

### ISSUE-005: Scoring engine

Owner: AI QA
Priority: P0
Estimate: 1 day

Acceptance criteria:

- Score is computed from weighted factor sum with cap at 1.00.
- Normalized and raw scores are both emitted.
- Score computation includes reproducible trace record.

Deliverables:

- scoring module
- score trace schema
- calibration tests

### ISSUE-006: Policy actions and gate decisions

Owner: AI QA
Priority: P0
Estimate: 1 day

Acceptance criteria:

- Bands are applied exactly as configured.
- Output action is one of pass, warning, review_required, block.
- Optional human-approval requirement is set for critical risk.

Deliverables:

- policy evaluator
- decision object
- policy tests

### ISSUE-007: Pull request comment publisher

Owner: Integrations
Priority: P1
Estimate: 1 day

Acceptance criteria:

- Comment includes score, action, top factors, and remediation hints.
- Re-runs update one canonical comment instead of spamming.
- Comment rendering remains readable on mobile and desktop.

Deliverables:

- comment template
- update-or-create logic
- rendering tests

### ISSUE-008: GitHub check run integration

Owner: Integrations
Priority: P1
Estimate: 1 day

Acceptance criteria:

- Check run status maps to decision policy.
- Check summary links to risk artifact.
- Error states are explicit and fail-safe.

Deliverables:

- checks API adapter
- status mapper
- integration tests

### ISSUE-009: Audit artifact generator

Owner: Backend
Priority: P1
Estimate: 1 day

Acceptance criteria:

- JSON artifact includes context hash, detected factors, score trace, decision, and timestamp.
- Artifact schema is versioned.
- Artifact can be downloaded from CI run artifacts.

Deliverables:

- artifact schema v1
- serializer
- CI artifact upload step

### ISSUE-010: Config and policy pack

Owner: Platform
Priority: P1
Estimate: 1 day

Acceptance criteria:

- Default policy loads from YAML.
- Env var overrides support threshold tuning.
- Invalid config fails startup with actionable error.

Deliverables:

- config loader
- default policy file
- schema validation

### ISSUE-011: Metrics and observability

Owner: Platform
Priority: P2
Estimate: 1 day

Acceptance criteria:

- Emit processing latency, rules fired count, and decision distribution.
- Trace id is attached to each run.
- Error logs include deterministic run key.

Deliverables:

- structured logger
- metrics emitter
- dashboard starter queries

### ISSUE-012: Security and secrets hardening

Owner: Security
Priority: P1
Estimate: 1 day

Acceptance criteria:

- No secrets in logs.
- Webhook secret and token handling documented.
- Least privilege GitHub App scope documented.

Deliverables:

- security checklist
- threat notes
- secrets handling tests

### ISSUE-013: Demo repository and replay harness

Owner: DX
Priority: P1
Estimate: 1 day

Acceptance criteria:

- Demo pull requests trigger each major risk band.
- Replay command can run on saved diff fixtures.
- Demo script produces screenshot-ready output.

Deliverables:

- demo fixtures
- replay command
- quickstart walkthrough

### ISSUE-014: Launch package

Owner: Founder
Priority: P1
Estimate: 1 day

Acceptance criteria:

- Readme includes 3-minute and 10-minute paths.
- Architecture diagram and one benchmark chart included.
- One social launch post draft and one long-form article draft prepared.

Deliverables:

- launch readme
- architecture diagram
- social copy drafts

## Suggested labels

- area:backend
- area:integrations
- area:scoring
- area:policy
- area:security
- area:docs
- priority:p0
- priority:p1
- priority:p2

## Risk register for v1

- False positives from broad pattern matching.
- False negatives for subtle semantic risk shifts.
- Diff truncation and API limits for large pull requests.
- Comment fatigue if update logic is not idempotent.

## Exit criteria for public launch

- At least 20 replay fixtures across low, medium, high, and critical bands.
- Stable median runtime under 30 seconds for medium pull request size.
- No open P0 defects.
- Documentation reviewed by one external early user.
