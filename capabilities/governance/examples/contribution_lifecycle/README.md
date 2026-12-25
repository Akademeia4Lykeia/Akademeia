# Which change reached the reader?

All projects, people, revisions, receipts and operations below are fictional except the explicitly identified local program observations. Work on paper. No repository, service, tool or private archive is needed. Predict each answer before scrolling to the discussion. The answers are visible. Use the [guide](../../../../docs/how_to/develop_and_integrate_contributions.md) for the general method.

## One correction

**Local rule, Field group edition 2.** Researcher Lin decides which population to describe. Jo maintains the Field manual and may authorize a short branch, update the correction branch’s remote ref, publish a proposal and integrate an accepted change after separate review. Field requires a merge retaining both parents. Sam reviews and recommends. Coordinator Fay decides completion. Author Ari may edit and commit only the divisor explanation and example on the existing correction line. Reader Kim may compare the supplied copies and return advice. Lin wants every observation in a complete finite list counted once, including repeats.

**Field CONTRIBUTING, filled from the [template](../../templates/CONTRIBUTING.template.md).** Send Jo the explanation and cumulative difference against Field main, with the population, checks and unresolved uses. Follow edition 2 above. Protect local drafts, have Sam review the full proposal and record Lin’s interpretation and Fay’s decision before Jo integrates. Return uncertain service outcomes to Jo.

| Supplied record | Relevant content |
| --- | --- |
| Field main F0 and common base | “Divide the sum of squared deviations from the mean by N − 1.” Example for 1 and 7 u gives 18 u². |
| Correction F1, parent F0 | “For a complete population divide by the positive count N, including repeats.” Example still gives 18 u². |
| F2, parent F1 | Only the example changes to “For 1 and 7 u, divide the sum 18 u² by 2 to get population variance 9 u².” |
| Jo’s directory at F0 | Sam’s staged glossary, unstaged edits to it and new sketch remain there. No unmerged entries. An external preview folder is shared. |
| Ari’s registered worktree at F1 before the example edit | Clean index, no pending operation, no output collision in the assigned paths. The correction branch already carries F1. |

**Predict.** Can Kim judge F2 without changing anything? Where should Ari finish it? What does Sam miss by opening only F2’s commit?

**Reading.** Kim can support F2 for Lin’s list using the [divisor comparison](../../../../docs/how_to/develop_and_review_research_software.md#diagnose-the-divisor). F1 contradicts its own definition. Without the complete-population premise, the choice between a population description and a sample estimate remains open for Lin. Even if Kim has a writable directory, the reply completes only advice.

Ari should continue in the F1 worktree, check the staged example alone and verify F2 and its parent afterward. Leave Sam’s three changes and the common preview untouched. If no line carried the definition, Jo could authorize a short line from F0 through review and preservation. If only the occupied directory were available, wait or obtain separate space and an available line. Directory isolation alone would still leave the preview exposed. Keep experimental estimates separate until Lin chooses their purpose. The correction can retire only after the designated work is recoverable and Jo obtains retirement authority. A permanent line would require a maintenance decision.

### Proposal as received by Sam

The following uses the [native PR headings](../../../../.github/pull_request_template.md).

**Purpose and contribution.** Field readers need the spread of the complete list. This covers the manual correction for issue 7.

**Changes.** From F0 through F2 the definition counts all observations and the example now uses the same divisor. Readers following the old formula would get a different quantity.

**Verification.** I compared both passages with Lin’s definition and reused the small population [observation](#match-the-observations). I have no evidence yet of which manual the group opens.

**Review notes and remaining work.** Sam should check the target’s summary too. Jo will verify publication and Lin will identify the selected copy.

**Challenge.** Sam’s first favorable review covers F0 to F2. Now main advances to F3 from F0, adding “Use the sample divisor” to the quick card. The example still works. The cumulative review must include the conflicting instruction at the reader’s entry point. Return it to Jo. Under a separate illustrated grant Ari updates the line against F3 and changes the card to “Use N for the complete list.” Sam compares that F4 result with F3, covering definition, example and card. Lin confirms the interpretation and Fay accepts the work. Sam’s recommendation alone could do neither.

### Recover the proposal

Read down one row at a time. All service observations concern FieldHub, Field, correction F4 into main F3, Jo’s submission attempt J6. What can Jo safely do next?

| Evidence available | Decision |
| --- | --- |
| Remote correction ref reads F4. The proposal reply is lost. | The ref update is visible. Hold creation while looking for J6 and the matching proposal, including closed entries and pending activity. |
| Same record, now with J6 receipt and matching open PR 12 at F4 | Reuse PR 12. No second submission. The issue citation alone leaves its Development link unknown. |
| Alternatively the service cannot resolve J6 | Keep the verified ref and ask the service custodian for the attempt record. A blank list alone cannot exclude deletion or delay. |
| Alternatively J6 was conclusively rejected before creation, with no pending or duplicate request | Verify current authority and safety before a new attempt. A later synchronization step never started. |

In the successful story PR 12 supplied F4 for Sam’s final review. After both decisions Jo verifies the unchanged target, approval and allowed merge. FieldHub records F5 with parents F3 and F4. The three passages match the review. A squash with identical text would fail this group’s two-parent requirement.

Jo’s local main still reads F3. After authorized alignment it reads F5, but Lin’s reader still selects F0. All component checks can pass while Lin sees 18 u². Only after authorized selection and a reading of F5’s definition, example and card can Lin report using the correction. Here Local Stable and Shared Baseline can point to F5 after one integration. See [verification](../../../../docs/how_to/develop_and_integrate_contributions.md#verify-use-and-maintain-the-result).

## Two repositories

**Lab rule 3, fictional.** Lin requires descriptive variance and also wants a display in original units on request. Jo owns the Ledger calculation manual and approves its changes after review. Mei owns the Window display manual and controls its drafts and integration. Sam independently reviews both. Fay accepts assigned work. Each maintainer uses a reviewed proposal for their own shared base. The group selects editions together through Lin. A Research actor helps Lin retain the question and the version pair. An AI agent can receive any one of the assignments below. A reader can inspect the same records directly.

For a complete finite population of N equally weighted observations in u, count repeats and require N positive. Population variance is the sum of squared deviations from the mean divided by N, in u². Standard deviation is its nonnegative square root in u. Neither describes uncertainty in the mean here.

| Source | Complete relevant instructions |
| --- | --- |
| Ledger L0 | “Record population key and variance in u².” The divisor is implicit. |
| Ledger L1 | “Record population key and variance in u². Divide by N, counting repeats.” Same record format. |
| Window W0 | “Read variance in u². Show the value as variance in u².” |
| Window W1 draft | “Read variance in u². For spread show the value as standard deviation in u. For variance keep the value in u².” |
| Selection S0 | Use L0 with W0 for variance only. Archived card for population A (1, 7) reads variance 9 u². |
| Proposed S1 | Use L1 and the reviewed Window replacement. A is (1, 7), B is (2, 10), both in u. Request spread and variance separately for each. |

In this paper exercise a reader transcribes keyed records into the display instructions. There is no program call or shared build. The printed card and its summary follow Window. A second notebook reads just the unchanged key. The assignments have independent starting states.

**Predict.** For A and B, what value and unit would W1 display for each request? Compare your predictions with the variance for each population in the Python excerpt and the corresponding displays in the independent C++ excerpt below. Which error could a variance of 1 u² hide?

**Conditions supplied with each of the three issues.** Use the named materials directly or an authorized verified equivalent. Keep within one paper comparison and discuss material extra cost first. At a gap try proportionate permitted alternatives, then report the attempt, last verified step, usable result, limit, resolver and evidence needed through the reply. Reconcile uncertain effects before repetition. A new alternative to fundamental design, such as moving validation to all callers, suspends everything including unrelated writing. Preserve the evidence and await the responsible decision. Sam compares each return against its issue and original materials. Fay judges completion. A field naming R1 as the starting draft while the issue says R0 must be rejected before editing. This is a paper requirement. No automatic check was exercised.

### Match the observations

**Supplied observations.** For each assignment, take the [Lab packet](#two-repositories) from **Lab rule 3** through **Conditions supplied with each of the three issues**, including that paragraph. Add the source and tool descriptions and both output excerpts below. Stop before **Discussion**. Then include only the chosen assignment and the materials it specifies.

These are excerpts of separate local runs on December 25, 2026. The [exercise record](../software_quality/README.md#local-observations-for-the-sources-in-this-edition) gives the full scope. The SHA-256 values identify the source bytes for checking a redistributed copy. No common data file connects the programs.

[Python source](../software_quality/population_variance.py), Python 3.9.23 with bytecode writing disabled, SHA-256 `dd356a5cb90275e1635807e08c581344a121dbac840eb8f20de2c1b9caa06dca`.

```text
[1.0, 7.0] u | population variance | expected 9 u² | actual 9 u²
[2.0, 10.0] u | population variance | expected 16 u² | actual 16 u²
```

[C++ source](../software_quality/report_variance.cpp), GCC 11.5.0 with `-std=c++17 -Wall -Wextra -pedantic`, SHA-256 `a4691eefa9cbe54400b7c1107ff84f48badd15ebe600724cf3f3c732b12cc615`. The separately run binary printed these lines for embedded inputs.

```text
9 u² | request standard deviation | expected standard deviation 3 u | actual standard deviation 3 u
9 u² | request variance | expected variance 9 u² | actual variance 9 u²
16 u² | request standard deviation | expected standard deviation 4 u | actual standard deviation 4 u
16 u² | request variance | expected variance 16 u² | actual variance 16 u²
```

**Discussion.** Read the actual text at the right of each line. The reporter takes the square root once only for deviation. Compare by the population’s observed variance and each requested use. Here the two variances distinguish the cases. The reporter alone identifies no population.

| Documentary match only, in reverse order | Independent C++ display for that input |
| --- | --- |
| B (2, 10) u, Python population variance 16 u² | Embedded 16 u² gives standard deviation 4 u or variance 16 u². No transfer tested. |
| A (1, 7) u, Python population variance 9 u² | Embedded 9 u² gives standard deviation 3 u or variance 9 u². No transfer tested. |

Reordering preserves both matches. Assigning 16 to A and 9 to B preserves counts and values but contradicts both Python lines. If two populations shared a variance, keep each population key separately. W1 would show 9 u for A instead of 3 u. Zero and one hide this error numerically. Check the labels too. Returning 3 for both requests at 9 would wrongly convert the variance even with successful exits.

Python matched eight of eight cases, five results including 8 u² for (1, 1, 7) and zero for (4) and (4, 4), plus three expected rejections for empty input and inputs containing NaN or positive infinity. C++ matched fourteen of fourteen requests, eight results including both uses of zero and one with their respective units, plus rejection of −1, NaN and positive infinity for each use. The source bodies establish the exception types. The messages alone describe reasons. Both runs and the build exited successfully. These small exact integer references establish no general precision guarantee.

If Python had given 18 for A, the reporter result at 9 would stand independently. Without a reporter run one could still judge the calculation and compare definitions. The two actual matches support documentary compatibility for these requests. To establish combined operation obtain the selected code, actual received records and observed presentation together. Return to [dependency tracing](../../../../docs/how_to/develop_and_integrate_contributions.md#trace-dependencies).

### Impact assignment

**Issued by Jo and Mei to analyst Pat, impact edition 1.** Include the [Lab packet and supplied observations](#match-the-observations). Under Lab rule 3 above, assess S1 for Lin from L0 to L1 and W0 to W1. Use only the supplied table, definitions, reader description and local observations on this page. Read the clean paper snapshots with a text viewer. No pending operations. Return only a reply listing direct and indirect recipients, evidence, minimal action, order and gaps. No edits or service access. [Blank form](../../templates/assess_repository_impact.template.md)

**Direct comparison and Pat’s return.** Trace what each reader actually takes.

| Recipient | Finding and next evidence |
| --- | --- |
| Window reader | Manual dependency established. W1’s literal spread rule fails for A and B on paper. Mei must correct the rule and verify the selected card for both requests. |
| Summary editor | Depends on the displayed quantity. A repeated wrong caption is plausible until inspected. Check the actual summary. If only the caption is wrong, fix that and its dependent views alone. |
| Notebook | No effect identified on its key lookup. A changed schema or key would reopen it for Jo. |
| Lin | S0 still selects the earlier pair. After review select the verified pair and check the active input and display. Editing a settings file the reader ignores cannot establish selection. |

L1 can precede a corrected Window because W0 still reads the same variance record. A receiver supporting both an old and a new schema could go first if checked on both. Isolate the new pair until joint adoption if neither intermediate pair works. Changing only a private variable name with verified unchanged behavior needs no recipient edit. With Window unavailable and no permitted equivalent, keep Ledger’s result and ask Mei for the selected reader before judging its effect. Link this assessment from the proposal.

### Diagnosis assignment

**Issued by Mei to Pat, diagnosis edition 1.** Include the [Lab packet and supplied observations](#match-the-observations). Under Lab rule 3 compare the following Window copies with L1 and S1 above. Use only these supplied texts and observations in a viewer. The paper merge of incoming D into checked-out C is paused with the description unmerged. The separate footer “Reviewed by Sam” is a colleague’s local draft. Report each intention, possible losses and open choice in the reply. No file or index changes, merge, continuation or cancellation. [Blank form](../../templates/assess_contribution_conflicts.template.md)

| Window description | Intention |
| --- | --- |
| Common W0, “Read variance in u². Show the value as variance in u².” | Preserve variance access. |
| C, “Show variance in u² using all N observations.” | Preserve the population definition. |
| D, “Show standard deviation in u on request.” | Add original units. |

**Direct comparison and Pat’s return.** Taking C alone loses spread. D alone omits the divisor and variance route. Concatenation leaves conversion unspecified. Preserve C’s input meaning and both requests with one conditional conversion. In the separate W1 variant, clean text composition still loses the conversion. Without Lin’s decision on the requested quantity, return both options and their units to Lin. Diagnosis gives Pat no power to edit.

For a rebase of D onto C instead, identify the current C-based result and the particular D commit being replayed before interpreting either side. If the description moved to a new card, follow the rename and check for later edits there. If somebody deleted the card while another revised it, ask whether its responsibility moved before restoring anything. If a concurrent correction changed the source of a generated preview, preserve the correction and have its owner regenerate and check the preview in isolated space. Another worktree can still share that output. Reopen any diagnosis affected by these changes.

### Resolution assignment

**Issued by Mei to editor Val, resolution edition 1.** Include the [Lab packet and supplied observations](#match-the-observations). Use Lab rule 3, L1, S1, the W0/C/D descriptions and raw output excerpts. Include the [three description rows](#diagnosis-assignment) without Pat’s answer. The merge of D into checked-out C over W0 is paused. Mei verified no intervening writer, unchanged sides, unmerged index and assigned paper draft R0 below. Lin requires both uses. Replace only the description in this paper copy using the text editor. Keep Sam’s footer. Return the combined copy, difference, protected work and remaining checks to Mei. No index update, Git action, publication or integration. [Blank form](../../templates/resolve_contribution_conflicts.template.md)

**Entrusted R0, complete.** Check these two lines before comparing the answer.

```text
Show variance in u² using all N observations.
Reviewed by Sam
```

**Direct reconstruction and Val’s return.** The following paper difference gives the complete R0 copy with the minus line and the resulting R1 copy with the plus line. The space marks unchanged text.

```diff
-Show variance in u² using all N observations.
+Read population variance in u² over all N observations. For standard deviation show its nonnegative square root in u. For variance show it unchanged in u².
 Reviewed by Sam
```

Sam’s text survives verbatim. The footer itself proves no review. Compare R1 with both rows and both uses in [the observation table](#match-the-observations). The instructions now give 3 u and 9 u² for A, 4 u and 16 u² for B, respectively. Mei still needs to check the selected display and summary and obtain separate permission for any Git action. A changed side or pending writer would suspend the edit until reconciled.

### Resume after one integration

Jo records L1 integrated. Mei has only the R1 paper return. Keep S0 pointing to recoverable L0 and W0 for variance. S1 remains partial. Mei must first reconcile the paused operation and determine whether a Window proposal exists. Match any receipt to the same attempt and target. Hold submission while uncertain. With authority, reuse a verified proposal or prepare one after confirming absence, obtain the missing review and verify the Window result before Lin changes selection. Recover each resource separately.

| Resource | What still matters |
| --- | --- |
| Ledger line | Reuse the recorded integration. Before retirement verify history and any private commits, writers and separate deletion permission with Jo. |
| Window worktree | Reconcile pending operation and Sam’s draft. Preserve recoverable copies and obtain consent and removal authority before retiring the directory. |
| Shared preview | Identify source, owner, active writers and recoverable output. Restoring a branch leaves stored data and service effects in place. |

If Mei offers the rule upstream, shared maintainers decide. Pending review leaves the local variant with Mei. Rejection leaves the same local work available for authorized use. Acceptance still requires checking the shared edition. If Group East selects that edition and Group West keeps S0, only East has selected the update. Check actual use separately. Reopen the [recovery guide](../../../../docs/how_to/develop_and_integrate_contributions.md#recover-the-next-action) or [capability](../../README.md).
