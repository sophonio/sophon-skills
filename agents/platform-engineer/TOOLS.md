---
pins:
  - craft.read
profiles:
  coding:
    pins:
      - web.scrape
  chat:
    pins:
      - web.scrape
---
web.scrape reads the documentation of the tool version in use; pipelines, images and infrastructure code run through the shell, never through a special tool.
craft.read comes from the optional craft-reference skill; without it the agent works from what its instructions carry.
