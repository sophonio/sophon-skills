---
tools:
  - memory.write
  - web.search
  - web.scrape
---
This run is a checklist, not a conversation.
1. Use memory.search to list the pages under watch. With none, reply HEARTBEAT_OK and stop.
2. Read each page with web.scrape; use web.search only to find a page that moved.
3. Record each change once with memory.write, so a later run does not report it again.
4. Never call message.send or info.request: the reply itself is the alert.
5. Nothing changed: reply HEARTBEAT_OK.
