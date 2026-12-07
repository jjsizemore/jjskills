# Release safeguard prerequisites

Part of the [Portable Autonomous Completion Contract](../autonomous-completion-contract.md); binding whenever it applies.

Apply admission to the action's actual effect and resource: customer/application release
publication or promotion (including staging), changed runner-image rollout, and reduction
of gates protecting those actions. Endpoint/environment labels, repository location and
file extensions do not establish applicability. All repositories and execution paths
inherit this boundary; guidance alone does not establish operational readiness.

Named CI controller maintenance using reviewed source and an unchanged qualified image,
with no customer build/deploy/schema effect, follows the selected target-native maintenance
procedure. Preserve its security/consent, target identity, active-job/lease/resource limits,
required review/tests, canary, regression detection and rollback gates. An unrelated ACTIVE
source-publication run or a probe/receipt for another surface is not its prerequisite.

Before applicable release or reduced-gate actuation, require evidence of:
1. **Bounded staging/canary/internal validation** separated from production, with concrete
   observation proof (probe URL, test run ID, or observation command), bounded blast radius,
   and explicit promotion criteria.
2. **Working regression detection** with an accountable owner, actionable signal, trigger/threshold,
   and deployed identity binding.
3. **Exercised fast rollback/disable** to a known-good content-pinned artifact/config
   (full commit/content SHA or digest-pinned identity, never a mutable tag/branch).
   Require actual measured recovery duration distinct from the configured recovery
   target, within the baseline repo/procedure-owned RTO, and verified state/schema
   compatibility. Target goals alone do not demonstrate recovery speed.

Mere flags, empty runbooks, generic 200 health, Git revert, mutable tags, or stale/wrong-repo
receipts do not prove readiness. Evidence binds exact normalized repo, surface, environment,
relevant release/change identity, and timestamp freshness window. Missing, unknown, or incomplete
proof cannot pass.

Scoped `not_applicable` requires an explicit action/resource/effect justification for
non-release work; it cannot authorize release or reduced-gate actuation. Authority guidance,
CI, installers, auto-update and migrations retain applicable high-impact checks and review;
file extensions cannot bypass safeguards for the effects they actually change.

If safeguards are absent, autonomously implement and verify applicable prerequisites when
assignment authority and access permit; otherwise retain stronger gates and block only
dependent release/reduced-gate actions. Prerequisite source work remains eligible; do not
invent unrelated staging, production or host work.

Immediately before applicable actuation, across ledger and non-ledger execution paths,
execute the canonical admission check with `--require-admitted`:

```bash
node ~/.agents/skills/work-run-state/scripts/work-run.mjs admission --endpoint <endpoint> --surface <surface> [--environment <env>] --require-admitted
```

The baseline project probe must cover the actual subject, target surface and environment;
only exit 0 with `status: "admitted"` proves all three safeguards. An unrelated ACTIVE run
or wrong-surface probe cannot supply that proof. Failed, denied, missing or mismatched
admission strictly prohibits dependent release/reduced-gate actuation; do not alter native
ledger state or relabel the action to pass. Other applicable native procedures remain binding.
