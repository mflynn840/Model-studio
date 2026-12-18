# Blockers

| ID | Blocker | Required resolution | Owner boundary |
|---|---|---|---|
| B-MS-001 | No tracked Model Studio package/config/test implementation exists in this checkout | Establish the first executable vertical slice before reporting product capability | Model Studio |
| B-MS-002 | Architecture inventory has names and suggested upstream labels, but no verified source/license/revision evidence for most entries | Complete per-entry source, code-license, weight-license, dependency, and revision tasks | Architecture registry |
| B-MS-003 | No licensed compiler SDK, Modalix device, firmware, or hardware test evidence is present in this workspace | Discover toolchain/device capabilities and record evidence in the runtime contract | SiMa Runtime integration |
| B-MS-004 | Supplied task campaign requests ~50,000 meaningful tasks; inherited checklists and the generated architecture queue cover only part of the planned scope | Decompose remaining product requirements only where independently verifiable; do not add count-only tasks | Both repos |
| B-MS-005 | Requested “all papers” cannot be mapped from 568 architecture names until each architecture's primary paper/source is verified; not every architecture has an arXiv paper | Resolve paper metadata and redistribution rights per architecture, then add verified PDFs and hashes | Documentation/research |
| B-MS-006 | Six reference repositories are present as untracked local checkouts; adding whole trees to Git would duplicate upstream repos and carry distinct licenses | Curate selected source snapshots with license notices and pinned provenance, leaving original `external/` untouched | Model Studio |

Blockers describe missing evidence or inputs. They are not assertions that an SDK or hardware capability does not exist.
