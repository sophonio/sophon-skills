---
pins:
  - craft.read
  - web.scrape
profiles:
  coding.subagent:
    pins:
      - fs.read
      - fs.find
      - fs.search
      - web.search
---
web.scrape reads the pages behind a product question; read tools are loaded from the start in a sub-agent run without a tools list.
craft.read comes from the optional craft-reference skill; without it the agent works from what its instructions carry.
