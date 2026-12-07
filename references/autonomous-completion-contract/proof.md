# Proof and terminal states

Part of the [Portable Autonomous Completion Contract](../autonomous-completion-contract.md); binding whenever it applies.

Default to direct execution with the smallest check that detects the actual risk.
Mechanical and source-only work needs deterministic checks and input binding, not
mandatory review. Behavior/product work needs targeted regression, affected checks,
and changed-path smoke; add one capable independent review bound to the current
subject only when a review trigger is present. Review triggers are defined by real
action/effect, never by file extension or task-class label: concrete security risk,
credential/secret handling, data-loss risk, release-admission effect, live-host safety
risk, an actual branch/repository/protected policy that requires review/approval, or
an explicit user requirement for review.

A trigger requires a concrete identified effect. Concrete security risk names a
vulnerability or attack path, not a vague possibility. Release-admission effect means
actual release actuation (publication/promotion or reduction of gates protecting those
actions), not merely touching release-adjacent files. Protected policy counts only
where the actual repository/branch policy requires review or approval. Credential/secret
handling, data-loss risk and live-host safety risk retain their fail-closed requirements.
Routine single-file fixes, mechanical/source-only changes, docs and style are not
triggers by themselves; any concrete trigger above still applies regardless of size
or file type.

Fresh-context independence does not universally require a different model. Reuse one
capable triggered review; a second review lane is required only for an identified risk
that needs distinct reviewer capability or an explicit protected repository policy.
Advisory, style, and pre-existing unrelated findings are nonblocking; agents validate/triage
findings, technically resolve false positives, and do not manufacture user approvals or
demand tracked tickets for every optional improvement. Initial review is scoped to the
work; subsequent review covers actual fixes/delta and affected integration, retains
unaffected settled proof, and rejects repeated resolved findings.
A maximum of three review/fix rounds is permitted for an unchanged strategy, after which
the owner autonomously reconsiders/simplifies or changes strategy with causal evidence
within remaining existing resource limits. No blind infinite loop, reset-by-renaming,
automatic approval at cap, automatic human “continue” checkpoint, or invented independent
new budget. Validated must-fix risks remain closed. Escalate only real contract-defined gates.
Honor actual user-invoked exhaustive/polish scope, but still bound convergence.
High-impact work adds checks for identified material risk, not every suite.
File extension never decides risk: Markdown/configuration/skill text is source-only
only when it has no operational effect; the same surface carrying security,
credential, data-loss, release, runtime, or live-host effects carries that effect's
proof tier, including triggered review and admission where applicable.
Record guidance, diagnostics, user/operator status, recovery/rollback and ownership;
use `Not applicable — reason` for absent boundaries. Apply the evidence bindings below,
not a session-only freshness test. Equivalent providers may satisfy review capability
unless an explicitly protected reviewer/owner must remain in the path; when a review
trigger is present, the triggered independent review cannot be omitted. A capable
independent agent review, bound to the exact change/diff and applicable base,
satisfies the triggered independent-review requirement unless actual repository
policy or branch protection explicitly requires GitHub approval. A pending reviewer
request alone is not a gate: check actual policy and route an eligible reviewer
only when approval is actually required.
Mechanical checks may supply the independent deterministic oracle. Lower proof tiers
cannot replace higher.
| Task class (by actual effect) | Applicable boundary evidence (scaled by actual risk/effect) |
| --- | --- |
| Mechanical / source-only guidance with no operational effect | Deterministic checks and input binding; no mandatory review or staging |
| Behavior / product change without review trigger | Targeted behavior regression, affected checks, changed-path smoke; no mandatory review |
| Behavior / product change with review trigger | Above plus one capable independent review bound to the current subject |
| Release-sensitive (actual publication/promotion or release-gate reduction) | Triggered-review tier above plus identified release guardrails and expected artifact/SHA evidence; release-adjacent source alone follows its actual effects |
| Deployment/promotion | Authorized target's merge/artifact/deployment/runtime/version/UAT chain only |
| Runner/fleet repair | Target-scoped lifecycle and runtime/admission proof under the selected procedure. |

Canaries are the selected procedure's default. Explicit authority for one named
slot may omit only canary scheduling, not target-scoped runtime/admission proof.
Fleet rollout and two-slot transitions still require the selected canary/
lifecycle evidence.

## Evidence bindings and invalidators

Retain full commands/results and the executed subject/input/environment binding.
Reuse sufficient proof until an affected fact changes; rebind delivery metadata
without recreating unchanged source evidence.

| Evidence | Reuse / refresh boundary |
| --- | --- |
| Local RED/GREEN, contracts, smoke | Reuse matching executed bytes, fixtures, commands, relevant dependency/interface/environment and consumer context. Refresh affected proof for changes to those inputs, insufficient binding or contradictory results. Session/time, helper, commit metadata or index-only divergence alone does not invalidate matching tested working bytes. |
| Independent source review | Reuse the same immutable source/diff and relevant base/integration context with sufficient reviewer capability/scope/proof. Refresh for changed source/context, insufficient proof or a material finding. Record equivalence for commit-only rebinding; any policy-required GitHub approval follows the hosted current-head/base binding below. |
| Required hosted checks/merge | Provider results and required approvals must bind the actual current PR head and applicable base. A changed head/base, check requirement or discarded approval requires the affected new provider result; another SHA's green checks are insufficient. |
| Authority/ownership preflight | Refresh affected actions for explicit scope delta, custody/access change or conflicting authoritative receipt; unrelated source tests remain reusable. |
| Host/job/lease/lifecycle/canary | Meet the selected procedure's freshness, same-window and exclusive-transaction rules. Refresh for mutation, process/session/guard transition, elapsed procedure window or Unknown/incomplete/contradictory state. Matching source bytes never extend live-host proof indefinitely. |

Rebase/base changes require an affected-consumer assessment. Identical leaf bytes
may retain unit/contract proof while changed integration paths are checked/reviewed.
Run the configured closeout oracle once at the actual final boundary with exact
HEAD/diff/PR bindings, not at unchanged administrative milestones.

## Terminal states

- `VERIFIED`: all requested endpoints satisfy applicable proof with an independent oracle.
- `BLOCKED`: every remaining unverified requested item genuinely depends on an exact
  external-human gate after permitted bounded recovery.
- `PAUSED`: recorded global budget/suspension requires whole-run pause, or immutable limits
  leave no authorized work reachable. Exhausted lane/boundary budgets park only that lane;
  independent lanes continue within their own remaining allowances. Never reset user/native
  sealed budgets or invent outages; controller-batching limits stay revisable as recorded.
`VERIFIED` also requires the delivery proof the recorded endpoint demands (see `closing-repo-work`, `work-run-state`).

Only the controller emits one whole-run terminal state; workers return proof/blockers.
Continue to the recorded endpoint: plans, delegation, local tests, PR/merge, phase/thread
status, one failing test, `done`, `MERGE READY`, green CI or `IN_PROGRESS` are not terminal
proof when more is required. Unmet proof withholds `VERIFIED`, not reachable authorized work.

Intermediate labels use existing report/phase/blockedReason fields, not new native
status enums: `EXECUTING` means an authorized causal action is available;
`WAITING_CI` names the pending run/head, one watcher/owner and decisive next event;
`HUMAN_BLOCKED` identifies only the lane needing exact unavailable access/permission
or mandatory presence after bounded recovery. Owner/lease waits are external waits,
not automatically human-only. Keep native runs active for external waits where
supported; whole-run terminal rules above remain unchanged.
