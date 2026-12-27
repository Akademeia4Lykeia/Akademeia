# Repair a page shared by two repositories

> Both links on our project page take us to the Night Log index. Fix the links on that page. Keep both repositories as they are. I’ll commit the change. Do we need a submodule for Clock Tools?

## Try it

Read [Harbor's page](harbor/sources.md) in the practice layout. Maya
authorizes editing that page alone on your working copy. Elena says L2
explains where to record a correction. Kai says C7 explains how to
identify a clock table. Open the two links and follow the instructions
before deciding what to change. Compare the page with the original.
What would change if Harbor needed its Git history to record the exact
commit for one or both sources?

## Worked answer

Both links open the Night Log index. That is the right destination for
only one of the two tasks. Elena explains how to comment on the original
entry. To identify the clock table, the reader needs Kai's instructions.
In `harbor/sources.md` leave the first link alone. Change only the
second target from `../night/docs/README.md` to `../clock/docs/README.md`.
From the edited page follow each index again. The first reaches
`entries.md`, “Where to record a correction.” The second reaches
`versions.md`, “How to identify the clock table.” Read the identifier
in the header. Each link now leads to the instruction its reader needs.
Leave the commit to Maya.

A precise reference suffices to find C7. Keep the repair fixed and vary
only which commits the container must record.

| Commits required in Harbor history | Consider |
| --- | --- |
| Neither | Two edition references |
| Clock only | Clock submodule and L2 reference |
| Night only | Night submodule and C7 reference |
| Both | Two separately selected submodules |

Without a Git container use references and flag any unmet history need.
None of these recommendations authorizes a repository change.

## If your group separately chooses a submodule

This optional procedure uses your own Git repositories, independently
of the practice files. Obtain approval for the container branch, network
origins, exact commits, local writes and integration steps. Start from a
clean development checkout with no outstanding operations, an unused
`clock` path and no conflicting module configuration. Set `clock_url`
to Kai's approved absolute URL and `c7` to the full commit he identifies.
Check the native rules and review the origin before contacting it.

```sh
git submodule add "$clock_url" clock
git -C clock checkout --detach "$c7"
git -C clock remote get-url origin
git -C clock rev-parse HEAD
git -C clock status --short
git add -- .gitmodules clock
git ls-files --stage -- clock
git diff --cached --submodule
```

Stop on any failure or discrepancy. Compare the effective origin with
the approved URL and HEAD with C7. Expect a clean module and one stage-zero
entry of mode 160000 for that commit. Inspect the path and URL in
`.gitmodules`. With separate page permission adapt the link from a page
at the container root to `clock/docs/README.md`. Keep L2 as an external
reference with Elena's edition and accessible location. For a root page named `sources.md`, check
`git diff -- sources.md` and, only with permission to stage that exact
change, run `git add -- sources.md`. Otherwise leave the page for its
maintainer and pause the combined commit. Reopen `git diff --cached`
and verify the complete staged result including the page, module path,
origin and selected commit before the authorized maintainer
commits it through the repository's own process. In the full Akademeia
revision, see the contribution procedure linked from
`capabilities/adoption/README.md`.

In a fresh clean checkout of that container commit with module recursion
off, compare `git ls-tree HEAD -- clock` with the index entry and inspect
`git show HEAD:.gitmodules`. Check local overrides and the effective
origin. An unpopulated directory can leave the pointer correct and the
instruction unavailable. With access and permission run
`git submodule update --init --checkout -- clock`. Repeat the origin,
HEAD, cleanliness and index checks above. Compare the actual files with
the selected C7 source and follow both links through to the instructions.
If C7 is unavailable, preserve L2 access and ask Kai for the selected
commit or access. Recheck the checkout before resuming. Never replace
local changes or silently select a newer tip.
