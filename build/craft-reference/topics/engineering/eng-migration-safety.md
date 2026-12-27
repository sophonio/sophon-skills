---
id: eng-migration-safety
summary: Expand, backfill, contract; lock risks by engine, resumable batches, deploy order, points of no return, review list.
reviewed: 2026-12
---
# Migration safety: expand, backfill, contract

During a rollout two versions of the code run against one schema. Each step below keeps both working.

## The three phases {#phases}

| Phase | Changes | Holds afterwards |
|---|---|---|
| Expand | add the new column, table or index beside the old; new columns nullable or defaulted | old code runs unchanged |
| Backfill | fill the new shape for existing rows while new writes already reach it | both shapes agree, shown by a query |
| Contract | tighten constraints, then remove the old shape | no running version reads or writes the old shape |

One release per phase. A rename or a type change is all three phases, never one statement.

## Locks and rewrites by engine {#locks}

| Engine | Usually brief | Blocks or rewrites the table | Safer form |
|---|---|---|---|
| PostgreSQL | add a column, nullable or with a constant default (11+); drop a column | most type changes and volatile defaults rewrite it; a plain index build stops writes; SET NOT NULL scans it under an exclusive lock | CREATE INDEX CONCURRENTLY, outside a transaction (a failed build leaves an invalid index to drop); constraint NOT VALID, then VALIDATE |
| MySQL 8, InnoDB | add a column with ALGORITHM=INSTANT; most secondary indexes with LOCK=NONE | a type change copies the table and stops writes | name ALGORITHM and LOCK, so the statement fails where it would fall back; each DDL statement commits by itself |
| SQL Server | add a nullable column | an offline index build; many type changes; a NOT NULL default on editions without online operations | ONLINE = ON where the edition has it; add a constraint WITH NOCHECK, check it later |
| SQLite | add or rename a column | any write holds the whole database; most other changes rebuild the table | a short transaction, or a new table, copy and swap |

A brief lock still waits behind a long transaction, and later queries queue behind it. Set a lock timeout and retry. The version in use decides: check its manual.

## Backfills that can stop {#backfill}

- Walk a unique, indexed key in ranges, not by offset: `where id > :last order by id limit :n`.
- One transaction per batch; save the last key with it, so a restart continues there.
- Make a batch safe to repeat: touch only rows still unfilled, and never write over a newer value.
- Start small (about 1,000 rows), pause between batches, and slow down on replica lag, lock waits or log growth.
- Turn on the new write path first, or rows written during the run are missed.
- Finish with counts: rows left unfilled, and rows where old and new disagree. Both are zero.

## Deploy order: a renamed column {#deploy-order}

| Step | Schema | Code | Way back |
|---|---|---|---|
| 1 | new column, nullable | writes and reads old | drop the new column |
| 2 | same | writes both, reads old | redeploy step 1 |
| 3 | backfill, compare | same | stop the job |
| 4 | same | writes both, reads new | redeploy step 2 |
| 5 | old column accepts missing values | writes and reads new | redeploy step 4, then copy new to old for the rows written since |
| 6 | drop the old column | same | restore, or roll forward |

Schema goes first when adding or loosening, code first when tightening or removing. Count jobs, reports, replicas and old app versions among the readers.

## Points of no return {#irreversible}

- Dropped or truncated data; a narrowed type or merged column that lost detail.
- New rows the old code cannot read: a new enum value, a missing field.
- Ids or events already sent to another system.
- A down script that recreates an empty column restores the shape, not the data.

Before such a step: a copy of the affected rows, a restore that was timed, and a wait of at least one release after the last reader left.

## Rehearsal {#rehearsal}

Run up, down and up again on a disposable copy with production-like row counts and the same engine version. Keep the duration, the locks seen and the disk growth. Run the previous release's tests against the new schema. Stop the backfill halfway once and resume it.

## Review checklist {#checklist}

- Which code versions run while this applies, and does each work with the schema before and after?
- What lock does each statement take, on how many rows, and for how long in the rehearsal?
- Is a data change apart from the schema change, batched and resumable?
- Is every new constraint already true of the existing rows, with the query that shows it?
- Do foreign keys and new query paths have an index?
- If a step fails halfway, what state remains, and can it run again?
- What is the last step that can be undone, and who decides to go past it?
