# Engineering task orchestration

This documentation campaign defines a reviewable work queue. It does not assert that an agent orchestration service or an automated Ralph loop is implemented.

- [Campaign rules](CAMPAIGN.md)
- [Agent roles](AGENT_ROLES.md)
- [Quality gates](QUALITY_GATES.md)
- [Progress and handoff](PROGRESS.md)
- [`state.json`](state.json): current campaign state
- [`work_queue.jsonl`](work_queue.jsonl), [`completed_work.jsonl`](completed_work.jsonl), and [`review_results.jsonl`](review_results.jsonl): append-only orchestration journals; currently empty because no product implementation task has been assigned in this campaign.
- [Master task checklist index](../MASTER_TASK_CHECKLIST.md)

The task records and dependencies in `docs/tasks/` are authoritative for the architecture registry. This directory describes how future implementation agents should select and report work.
