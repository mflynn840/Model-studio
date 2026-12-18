# Implementation campaign rules

## Scope

The active repositories contain planning documentation, not a tracked Model Studio product implementation or SiMa Runtime application. The next campaign should implement one executable vertical slice before expanding the architecture catalog. Keep the catalog and task state as planning data until each criterion has evidence.

## Work selection

1. Read repository status and preserve unrelated changes and untracked data.
2. Select a task whose dependencies are satisfied and whose required SDK, license, dataset, or hardware inputs are available.
3. Read only its referenced contract, upstream revision, and prerequisite task evidence.
4. Record expected file scope and verification commands before editing.
5. Keep product work to one independently reviewable objective, normally no more than four related implementation files.
6. Stop and mark the task blocked when its authoritative input is unavailable. Continue independent work.

## Worktree and integration

- Do not reset, stage, reformat, or delete unrelated user changes.
- Do not edit generated checklists or registry JSON directly; update their source or generator and regenerate.
- Avoid concurrent writes to the same file. A work item has one owner; reviewers are read-only until handoff.
- Never import `references/code/` as a runtime package. It is pinned reading material.
- Optional frameworks and vendor SDKs belong in isolated dependency workers, not the core package.
- Integration includes schema/dependency consistency, targeted unit and integration tests, and evidence review. Hardware checks run only when the named board/toolchain is available.

## Task status

Use the `docs/tasks/task_schema.json` states. `planned` means unstarted. `ready` requires satisfied dependencies and inputs. `blocked` must name the missing evidence/input and owner boundary. `implemented` describes code or specification work, not correctness. `tests_passed` and `verified` require attached command output and immutable artifact references; hardware-specific tasks additionally require exact device and toolchain identity.

## Release boundary

Only Model Studio owns model lineage and promotion. SiMa Runtime reports compilation, execution, profiling, and device observations for the exact bundle digest. Neither a successful portable export nor a compiler exit status alone qualifies a model for release.
