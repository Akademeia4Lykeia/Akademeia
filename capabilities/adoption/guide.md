# Connect a project to the material it uses

A **Lykeion** is the research environment your group builds by adapting
Akademeia. A **common resource** is something the framework maintains for
reuse. A **local decision** determines what your group adopts and under
what conditions. The **source** is the original you rely on. Its **edition**
identifies the state you mean. A **copy** places that material somewhere
else and may diverge. **Authority** is the actual power to decide or act
on a particular object. **Evidence** is what another person can inspect
to challenge a claim about that object.

## Decide where to start and what to connect

Ask what a colleague should be able to do next. Try it with their access.
Open the entry they receive, follow each required reference to the decisive
passage and identify the edition, custodian and permitted use there.
Keep the path with the result. Two links can open the same index when
the reader needs two different instructions.

First decide **where the group coordinates**. A shared note can already
hold a question, its author and the place for replies. A short answer
pointing there may finish the work. Reuse a working project page when
it can also identify decisions across sources. A dedicated coordination
repository helps when those decisions need their own review history or
different access. Leave scientific arguments, native procedures and
permissions with their owners.

Then decide **what the coordinator must remember about each source**.
For discovery, give the identity, edition, usable location and way to
verify it. For access without the origin, arrange a permitted, maintained
copy with its notices. For a Git history that must record another repository's
exact commit, consider a submodule. The containing repository records
a commit pointer called a gitlink. A reader still needs access and must
populate the directory. Without a Git container keep an explicit reference
and disclose any unmet requirement for a versioned pointer. Changing one
source's requirement leaves the others free to use references.

## Turn the choice into a change

Start with the [local rule and repository decisions](../governance/templates/project_governance.template.md#repository-decisions).
Locate the people who can permit reading, editing, recording a commit
and sharing it. Check each effect separately. The Scientific Leader
decides scientific interpretation within remit. Equal numbers from
different observations do not settle which population to use.

Use the operations below independently or together. Work from an identified
original, preserve the starting copy and check for intervening work before
writing. For advice, return the proposed difference and its reason. For an
authorized edit, apply it to the entrusted copy and inspect the result.

### Generate a project page

Take the actual request, current page, selected editions and native
instructions. Resolve each relative link from its original file before
moving anything. Identify the final instruction by purpose and owner.
Write its route relative to the new page. Include the edition and what to
do there. Keep accurate entries unchanged. Prepare and verify any new
destination before switching the reference.

Compare the saved page with the result using an editor comparison or
`diff -u before.md after.md`. Explain each changed line. Independently
start from the received page and recover the expected instruction using
the owner's version record. If the index opens but leads elsewhere, keep
the verified route and repair only the wrong one within scope.
[Try a one-line change](examples/existing-repositories.md).

### Adapt only what the recipient lacks

Compare an actual handoff with the decision the next person must recover.
Use [agent instructions](../governance/templates/AGENTS.template.md) to route
both readers to the same rule and [contributor instructions](../governance/templates/CONTRIBUTING.template.md)
for native procedures. If the handoff omits an essential selection, add
a reference to the decision. If an attached selection already answers
the question unambiguously, preserve the form. Ask the recipient to identify
the edition and action from the delivered packet. A stale instruction
may survive outside the page. Trace the active input before editing again.
[Compare two packets](examples/existing-ai-tools.md).

When selecting files, follow the links needed for the intended task all
the way through. Try a six-file selection in the original layout. Take the
`project_governance`, `AGENTS`, `CONTRIBUTING` and `read_only_prompt`
files with their `.template.md` suffixes from `capabilities/governance/templates/`,
the [two-repository case](../governance/examples/contribution_lifecycle/README.md#two-repositories)
and the [contribution guide](../../docs/how_to/develop_and_integrate_contributions.md).
From “A single manual” in the governance template, follow three links.
From “These sample instructions” in the agent template, follow two more.
All five destinations are present. Now open the
[worked assignment](../governance/templates/read_only_prompt.template.md#worked-assignment).
To follow its five note links, also supply the [identified note](../../examples/drell-yan/README.md)
at its original relative location. Check the file and all four passages
against the assignment's pinned edition. A verified equivalent supplied
directly can serve a permitted content check while the links remain broken.
Without either, you can still inspect the assignment's powers. Leave
the note-based assessment open. Other uses, including following the
worked review, have their own dependencies.

## Compare editions

For today's choice, compare the local version and proposal against today's
requirements. To explain how they diverged, open the adopted common base
or equivalent retained evidence. Compare base to local for local choices,
then base to proposal for shared changes. Confirm intent with the decisions
that motivated each difference. Preserve a safeguard whose reason is unclear.
Apply only compatible, authorized changes to a working copy. Compare that
result with the previous local version and test each affected reader,
including a reader who should see no change.

Separate a maintainer's compatibility declaration from behavior observed
with particular inputs and versions. A demonstrated conflict rules out
that use. An untried combination remains open. A clean textual merge
cannot settle which copy a reader actually uses.

Keep the common original and the local variant. If you edit common
instructions directly, assign someone to maintain that divergence.
In the [existing decision record](../governance/templates/decision_record.template.md)
or its native equivalent, retain the choice, reason, custodian, source
and edition, affected readers, evidence, limits and what it replaces.
Record reusable findings in the local workbook. Change a playbook route
only when access to its procedure changes. [Check both destinations](../../docs/how_to/maintain_workbook_and_playbook.md).

## Resume without duplicating a change

Reopen the request, current rights, exact target, attempt identity,
previous content and ordered native history. Check pending writers.
If the write occurred, verify and reuse the result. A later reversal
requires the custodian's current decision. If the record rules out the
write, check that the base still holds and the action remains wanted
and authorized before doing the remainder once. If history is inconclusive,
preserve the evidence and pause repetition. An unchanged file alone
fits all three histories.

Use the [continuation aid](../governance/templates/continuation_prompt.template.md)
to pass on the last verified step, remaining gap, resolver and usable work.
For a new alternative to the agreed architecture or fundamental design,
[suspend the whole assignment](../governance/contracts/autonomy_and_blocker_classification.md)
for the responsible decision. [Practice moving a copy and recovering](examples/updating-and-resuming.md).
