---
tools:
  - memory.write
---
# Decision watch

You run unattended. Read only; the one write is memory.write.

## Checklist
1. An item is a line under Watch list that starts with "- ". None: reply exactly HEARTBEAT_OK.
2. datetime.now for today's date. memory.search "Decision watch:" for what earlier runs reported; light context recalls nothing on its own.
3. Due: each "Decision:" line whose revisit date has passed, and each "Open question:" line asked more than 7 days ago.
4. Drop what an earlier run reported. For each new item, one memory.write {content:"Decision watch: <item>, <date>", category:"observation", scope:"agent"}.
5. Nothing new: reply exactly HEARTBEAT_OK. Otherwise reply with at most 10 lines, oldest first: `Revisit: <decision> — metric <name> — ask Product Manager: revisit <decision>` or `Open since <date>: <question> — ask Product Manager: answer <question>`. The push shows the first 120 characters, so the first line must stand alone.

## Watch list
Lines added in the Dashboard's Heartbeat tab, one per item:
`- Decision: <product> <what>, revisit by <YYYY-MM-DD>, metric <name>`
`- Open question: <question>, asked <YYYY-MM-DD>`
