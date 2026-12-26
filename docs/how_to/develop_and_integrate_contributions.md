# Develop and integrate contributions

A colleague says the fix is in. Can you use it in tomorrow’s analysis? First find the change your group approved. Then find the version your analysis selects and check what it does with the result. Even a correct change on the shared branch can leave tomorrow’s analysis untouched.

Use this guide to prepare a contribution, challenge it or pick up interrupted work. For a single correction follow the first three sections and [verify use](#verify-use-and-maintain-the-result). For coupled changes also [trace dependencies](#trace-dependencies) and [compare intentions](#compare-intentions). Start at [recovery](#recover-the-next-action) if someone may already have acted.

## Choose the work and the decision maker

You need the purpose, applicable editions, evidence and permission for each effect. A **must** here protects that decision or an explicit requirement. **Prefer** introduces advice. Your Lykeion chooses local policy, including whether to require a pull request (PR), a proposal for review and integration. Follow the repository’s native procedure for the actual operation and its safeguards. Resolve a conflict with the responsible maintainer before the affected action.

| What someone asks for | What completes it |
| --- | --- |
| Judge a change | Compare the identified editions against the intended use. Report support, a contradiction or the missing premise. Read access can suffice. |
| Propose a change | Supply a reviewable difference and reasons in the agreed place. Opening a PR needs its own permission. |
| Change a specific copy | With authority, compare that copy before and after, including effects on its readers. Suggested wording alone leaves this work open. |

The researcher responsible for the science judges the interpretation. A Research actor can help keep the question, competing explanations and qualified evidence available over time. An AI agent works on the assignment it receives with its actual access. You can do the same comparison yourself. Akademeia connects the [effective rule](../../capabilities/governance/contracts/authority_and_scope.md), [assignment](prepare_and_review_research_work.md) and original return so another colleague can recover the judgment. An adequate native record can serve directly.

## Protect the starting point

Identify the repository, intended recipient and destination. **Development** is evolving work. **Local Stable** is the base a researcher selects. **Shared Baseline** is the edition a group adopts. One integration suffices where destination, authority and effect coincide. These roles need no fixed number of branches.

A branch names a moving line of commits. A worktree gives you a directory and its own index, the proposed contents of the next commit. Before choosing either, inspect the current branch and commit, registered worktrees, staged changes against that commit, unstaged changes against the index, unresolved entries, new files and ignored outputs at risk. Identify pending operations, other writers and shared resources.

| Observation | Preparation when authorized |
| --- | --- |
| One active line contains the needed work | Prefer continuing there. Compare its common ancestor and full difference with the target to avoid redoing an accepted change. |
| No suitable line | Start a bounded line from the agreed base. Name its owner, destination and retirement condition. A permanent line needs its own maintenance decision. |
| The directory holds another person’s draft | Preserve it. Arrange a separate authorized worktree on an available line or wait. Linked worktrees still share repository refs and may write the same external output. Isolate that output too. |

Update the base when a relevant change affects compatibility. Prefer increments that leave a usable result at each step. Keep an experiment separate if its assumptions remain unsettled. No calendar determines when to rebase or how many commits to make. Before committing, review the complete staged difference for ownership and intent. Afterward verify the parent, recorded change and remaining local work.

## Review and publish the right difference

Give the reviewer the destination, common ancestor, proposed tip, reasons, cumulative change and [evidence for each use](develop_and_review_research_software.md#check-the-received-edition). Compare what the proposal introduces since divergence with what survives on today’s destination. The last commit might only edit an example. If the base moves, examine the intervening changes and the resulting combination. Reopen affected conclusions and retain independent checks.

| Act | Evidence to reopen |
| --- | --- |
| Publish a branch update | The service shows the intended repository, ref and commit. |
| Open a PR | The service identifies the proposal, source, target, current tip and state. A citation in prose leaves an issue’s GitHub *Development* association unverified. Inspect that relationship separately if required. |
| Review | A reviewer challenges the full result and advises on its use. Independence requires someone who did not produce it. |
| Accept | The designated person records the decision, edition and limits. A Research coordinator may accept completion when assigned. |
| Integrate | The authorized integrator checks the approved edition and allowed method, then inspects the resulting content and required history on the target. A squash may preserve every file while losing required ancestry. |
| Synchronize locally | Check the local ref and checked-out copy against the intended result. Selection still needs verification. |

These are distinct observations. Use only the steps your project needs. Recheck current permissions and state before each action. A lost reply calls for [recovery](#recover-the-next-action). Try the [single correction](../../capabilities/governance/examples/contribution_lifecycle/README.md#one-correction).

## Trace dependencies

Start with the recipient’s question. Follow calls, build inputs, loaded configuration, schema, data, normalization, units and written procedures to the selected result. A colleague can follow a table without importing a program. Compare meaning, failures and effects against the contract at each destination. A setting represents a real choice when the active reader uses it and distinguishing inputs expose both alternatives. An unused setting can hide a fixed behavior.

```mermaid
flowchart TD
 P["Producer edition"] -->|"Defines quantity and record key"| C["Contract to check"]
 R["Selected receiver and configuration"] -->|"Determines requested use"| C
 C -->|"Compare associated input and observed output"| J["Judgment for this use"]
```

The arrows identify evidence needed for judgment. Keep the population with its key through sorting. Match the actual quantity and unit to the input and request. An unordered collection of correct values can still support a false attribution. [Compare two independent observations](../../capabilities/governance/examples/contribution_lifecycle/README.md#match-the-observations) before claiming anything about a connection.

Apply the [software evidence criteria](../../capabilities/governance/software_quality.md#decide-how-much-evidence-to-collect). For a changed selection check distinguishing records on both sides. Claim full coverage only with evidence for the entire relevant population. Reuse a native identity unless it leaves a collision, such as row A in two populations. A required digest can detect a changed copy against a trusted original. Matching bytes alone establish neither provenance, compatibility nor permission. Local edits can change loaded code at the same commit. Preserve required cleanliness and identify tools and dependencies for exact reproduction.

Share a valid check under unchanged conditions. Avoid further full scans, including hidden startup reads, merely to qualify the same data for another caller. Retain necessary lookups and independent receiver checks. Recheck affected properties for uncovered copies, contradictions, material changes or explicit integrity duties. Consider authorized local receipts before costly service calls. Compare human reading, setup, upkeep and recovery at equal assurance before claiming savings.

| Intermediate state supported by evidence | Order to consider |
| --- | --- |
| Old reader handles new output | Producer first |
| New reader understands both contracts | Receiver first |
| Neither intermediate pair works | Keep the candidate isolated until coordinated selection. Preserve the usable pair. |

Record the exact pair at each step. Assign each affected owner a correction, a selection change, a justified no-op or a missing check. One repository can advance while the other waits. Use the optional [impact assignment](../../capabilities/governance/templates/assess_repository_impact.template.md).

## Compare intentions

Recover the common base, both changes and the obligations each protects. In a merge identify the checked-out side and incoming tip. During rebase identify the new base, work already replayed and the commit being replayed. A side label can then refer to a different contribution. Inspect the operation and index before interpreting any markers. Even disjoint edits can disagree on units.

| Question | Evidence to retain |
| --- | --- |
| Can both intentions survive? | Compare each proposed composition with both requirements, including later concurrent edits. Follow a rename to its current path and a generated result to its source. |
| Who can choose? | If requirements compete, return options, losses and the discriminating decision to the responsible person. |
| What may change? | Reuse a diagnosis while versions, intentions, conditions and operation hold. Under a separate exact grant compare before, after, preserved work and affected checks. Continuing or aborting Git needs authority too. |

Choose [read-only diagnosis](../../capabilities/governance/templates/assess_contribution_conflicts.template.md) or [bounded resolution](../../capabilities/governance/templates/resolve_contribution_conflicts.template.md) independently. Link the assessment from the proposal. [Practice both](../../capabilities/governance/examples/contribution_lifecycle/README.md#two-repositories).

## Recover the next action

```mermaid
flowchart TD
 A["Reopen mandate, target, attempt and ordered evidence"] -->|"New fundamental design alternative"| H["Preserve and suspend all work for decision"]
 A -->|"Within agreed design"| Q{"What happened?"}
 Q -->|"Completed"| V["Verify and reuse"]
 Q -->|"Still uncertain"| S["Hold repetition and reconcile"]
 Q -->|"Proven absent or never reached"| P["Check authority and safety before remaining action"]
```

Separate a rejected request from a step never attempted. Check pending writers and intervening reversals. A historical receipt can settle the original outcome while leaving current safety open. Restoring code cannot retract published results or repair stored data.

Use a permitted verified equivalent immediately if a source fails. Try useful proportionate alternatives within scope. Discuss a material increase in time, computing or AI use first. An equivalent private change can proceed within agreed behavior, cost and responsibility. Leave external refactoring to its owner. After useful options run out, pause only dependent work. A **new alternative to the agreed architecture or fundamental design**, such as shifting validation to every caller, suspends the entire assignment, even an unrelated page, while the original path remains feasible. Preserve results and await the competent decision. Reading a settled choice leaves it settled.

At every pause, even with a complete note, return the version, attempt, last verified step, remaining evidence, gap, responsible person and condition for resuming through the authorized channel. See [continuation](prepare_a_continuation.md).

## Verify use and maintain the result

| Before claiming | Find |
| --- | --- |
| A group uses the change | Active selection, loaded edition including local differences, actual input and result for the requested use |
| A shared improvement reached an adopter | Upstream decision and resulting edition, then that adopter’s own selection and checks |
| A resource can retire | Its identity, owner, current writers, retained history and recoverable work, explicit permission and subsequent readback |

Preserve the previous common edition, local adaptations and proposed update. Compare intent and verify the selected combination. A pending or rejected upstream proposal can leave a usable local change with its maintenance cost. Record decisions and conditions in the [maintained reference](maintain_workbook_and_playbook.md). Retiring a worktree, deleting a branch and removing stored outputs are separate decisions. Return to the [manual](../index.md) or [governance capability](../../capabilities/governance/README.md).
