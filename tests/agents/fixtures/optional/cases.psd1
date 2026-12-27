# Optional-skill fixtures (family key SkillPolicy.OptionalSkills, roster key OptionalSkills), run by
# Invoke-AgentLintFixtures in build/AgentLint.psm1 against the real skills/ manifests. The schema of both keys and a
# whole family with an optional skill are section L of tests/agents/Test-AgentPackages.ps1; LINT-SKILL-UNUSED is
# tests/agents/fixtures/skills/cases.psd1.
# Family is the family every case uses; a case may replace OptionalSkills (the policy list). Agent names the roster
# entry checked: 'lists' has the optional skill, 'silent' does not, 'bare' lists it and requires no skill at all.
# Check picks the rule set:
#   mention    Text as Kind (soul, tools, heartbeat, readme or manifest) through the tool-name lint
#   pins       Lines as TOOLS.md through the pin rules
#   heartbeat  Lines as HEARTBEAT.md
#   requires   Requires (JSON) as the manifest's requires with ToolsLines as TOOLS.md; only MAN-REQUIRES counts
#   policy     the family's own lists against skills/ (MAN-SKILL-VERSION, MAN-SKILL-TOOLS)
# Expect 'fail' passes when an issue carries Rule (and Match, when set); 'pass' when there is no issue.
@{
    Family = @{
        SkillPolicy = @{
            Skills = @(@{ Name = 'craft-reference'; MinVersion = '1.0.0' })
            OptionalSkills = @(@{ Name = 'sentry'; MinVersion = '1.0.0'; Tools = @('sentry.list_issues', 'sentry.get_issue') })
        }
        Agents = @(
            @{ Id = 'lists'; OptionalSkills = @('sentry') }
            @{ Id = 'silent' }
            @{ Id = 'bare'; Skills = @(); OptionalSkills = @('sentry') }
        )
    }
    Cases = @(
        # ---- mentions: SOUL.md, TOOLS.md prose and README of exactly the agents that list the skill ----
        @{ Name = 'the SOUL of an agent that lists the skill names its tools'; Check = 'mention'; Agent = 'lists'; Expect = 'pass'
           Text = 'Read the error group with sentry.get_issue when the skill is installed.' }
        @{ Name = 'TOOLS.md prose of that agent names them'; Check = 'mention'; Agent = 'lists'; Kind = 'tools'; Expect = 'pass'
           Text = 'sentry.list_issues loads through tools.search when the skill is installed.' }
        @{ Name = 'the README of that agent names them'; Check = 'mention'; Agent = 'lists'; Kind = 'readme'; Expect = 'pass'
           Text = 'With the sentry skill the agent reads issues with sentry.list_issues.' }
        @{ Name = 'the tools of a required skill stay nameable beside it'; Check = 'mention'; Agent = 'lists'; Expect = 'pass'
           Text = 'Call craft.read for the checklist.' }
        @{ Name = 'another agent of the family may not name them'; Check = 'mention'; Agent = 'silent'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'OptionalSkills'
           Text = 'Read the error group with sentry.get_issue when the skill is installed.' }
        @{ Name = 'a conditional sentence with a negation does not let another agent name them'; Check = 'mention'; Agent = 'silent'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'OptionalSkills'
           Text = 'If sentry.get_issue is not in your tools, ask for the stack trace.' }
        @{ Name = 'the README of another agent may not name them'; Check = 'mention'; Agent = 'silent'; Kind = 'readme'; Expect = 'fail'; Rule = 'LINT-SKILL'
           Text = 'The debugger reads issues with sentry.list_issues.' }
        @{ Name = 'a tool of the skill that Tools leaves out stays unnameable'; Check = 'mention'; Agent = 'lists'; Expect = 'fail'; Rule = 'LINT-SKILL'
           Text = 'Close the group with sentry.update_issue.' }
        @{ Name = 'a negation does not let an agent that lists the skill name a tool Tools leaves out'; Check = 'mention'; Agent = 'lists'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'sentry.update_issue'
           Text = 'If it is not resolved, call sentry.update_issue.' }
        @{ Name = 'a negation does not let the README of that agent name it either'; Check = 'mention'; Agent = 'lists'; Kind = 'readme'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'sentry.update_issue'
           Text = 'The agent never calls sentry.update_issue.' }
        @{ Name = 'a negation does not let another agent name a tool Tools leaves out'; Check = 'mention'; Agent = 'silent'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'sentry.update_issue'
           Text = 'If it is not resolved, call sentry.update_issue.' }
        @{ Name = 'a negated tool of a skill outside the policy keeps the general rule'; Check = 'mention'; Agent = 'lists'; Expect = 'pass'
           Text = 'There is no pagerduty.list_incidents here.' }
        @{ Name = 'the wire form of an optional tool fails in the SOUL of an agent that lists the skill'; Check = 'mention'; Agent = 'lists'; Expect = 'fail'; Rule = 'LINT-WIRE'; Match = 'sentry.get_issue'
           Text = 'Read the error group with sentry_get_issue when the skill is installed.' }
        @{ Name = 'the wire form of an optional tool fails in the SOUL of another agent'; Check = 'mention'; Agent = 'silent'; Expect = 'fail'; Rule = 'LINT-WIRE'; Match = 'sentry.get_issue'
           Text = 'If sentry_get_issue is not in your tools, ask for the stack trace.' }
        @{ Name = 'the wire form of an optional tool fails in manifest text'; Check = 'mention'; Agent = 'lists'; Kind = 'manifest'; Expect = 'fail'; Rule = 'LINT-WIRE'; Match = 'sentry.list_issues'
           Text = 'Reads issues with sentry_list_issues.' }
        @{ Name = 'the wire form of a tool Tools leaves out fails'; Check = 'mention'; Agent = 'lists'; Expect = 'fail'; Rule = 'LINT-WIRE'; Match = 'sentry.update_issue'
           Text = 'Close the group with sentry_update_issue.' }
        @{ Name = 'the manifest text of an agent that lists the skill may not name them'; Check = 'mention'; Agent = 'lists'; Kind = 'manifest'; Expect = 'fail'; Rule = 'LINT-SKILL'
           Text = 'Reads issues with sentry.list_issues.' }
        @{ Name = 'a negation does not let the manifest text of that agent name them'; Check = 'mention'; Agent = 'lists'; Kind = 'manifest'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'README.md'
           Text = 'If sentry.get_issue is not in your tools, ask for the stack trace.' }
        @{ Name = 'a negation does not let the HEARTBEAT.md of that agent name them'; Check = 'mention'; Agent = 'lists'; Kind = 'heartbeat'; Expect = 'fail'; Rule = 'LINT-SKILL'; Match = 'README.md'
           Text = 'If sentry.list_issues is not in your tools, reply HEARTBEAT_OK.' }
        @{ Name = 'a tool of a skill outside the policy stays unnameable'; Check = 'mention'; Agent = 'lists'; Expect = 'fail'; Rule = 'LINT-SKILL'
           Text = 'List the incidents with pagerduty.list_incidents.' }

        # ---- pins: never ----
        @{ Name = 'an optional tool is never pinned'; Check = 'pins'; Agent = 'lists'; Expect = 'fail'; Rule = 'TOOLS-PIN-UNKNOWN'; Match = 'optional'
           Lines = @('---', 'profiles:', '  chat:', '    pins:', '      - sentry.list_issues', '---', 'Issue list.', '') }
        @{ Name = 'a required skill is still pinnable'; Check = 'pins'; Agent = 'lists'; Expect = 'pass'
           Lines = @('---', 'profiles:', '  chat:', '    pins:', '      - craft.read', '---', 'Checklists.', '') }

        # ---- HEARTBEAT.md: never ----
        @{ Name = 'an optional tool is never declared in HEARTBEAT.md'; Check = 'heartbeat'; Agent = 'lists'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'sentry.list_issues'
           Lines = @('---', 'tools:', '  - sentry.list_issues', '---', 'Check the issues. Reply HEARTBEAT_OK when nothing changed.', '') }
        @{ Name = 'a HEARTBEAT.md body may not use an optional tool'; Check = 'heartbeat'; Agent = 'lists'; Expect = 'fail'; Rule = 'HB-BODY'; Match = 'sentry.list_issues'
           Lines = @('---', 'tools:', '  - craft.read', '---', 'Call sentry.list_issues. Reply HEARTBEAT_OK when nothing changed.', '') }

        # ---- requires: the share of Skills only ----
        @{ Name = 'requires without the optional skill passes'; Check = 'requires'; Agent = 'lists'; Expect = 'pass'
           Requires = '{"skills":[{"name":"craft-reference","minVersion":"1.0.0"}],"tools":["web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - web.scrape', '---', 'Pages.') }
        @{ Name = 'the optional skill in requires.skills fails'; Check = 'requires'; Agent = 'lists'; Expect = 'fail'; Rule = 'MAN-REQUIRES'; Match = 'requires.skills must equal'
           Requires = '{"skills":[{"name":"craft-reference","minVersion":"1.0.0"},{"name":"sentry","minVersion":"1.0.0"}],"tools":["web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - web.scrape', '---', 'Pages.') }
        @{ Name = 'an optional tool in requires.tools fails'; Check = 'requires'; Agent = 'lists'; Expect = 'fail'; Rule = 'MAN-REQUIRES'; Match = 'sentry.list_issues'
           Requires = '{"skills":[{"name":"craft-reference","minVersion":"1.0.0"}],"tools":["sentry.list_issues","web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - web.scrape', '---', 'Pages.') }
        @{ Name = 'an agent without required skills keeps requires to tools'; Check = 'requires'; Agent = 'bare'; Expect = 'pass'
           Requires = '{"tools":["web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - web.scrape', '---', 'Pages.') }
        @{ Name = 'an agent without required skills may not require the optional one'; Check = 'requires'; Agent = 'bare'; Expect = 'fail'; Rule = 'MAN-REQUIRES'; Match = 'requires.skills is not allowed'
           Requires = '{"skills":[{"name":"sentry","minVersion":"1.0.0"}],"tools":["web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - web.scrape', '---', 'Pages.') }
        @{ Name = 'a pinned optional tool does not make requires.tools right'; Check = 'requires'; Agent = 'bare'; Expect = 'fail'; Rule = 'MAN-REQUIRES'
           Requires = '{"tools":["sentry.list_issues","web.scrape"]}'
           ToolsLines = @('---', 'pins:', '  - sentry.list_issues', '  - web.scrape', '---', 'Pages.') }

        # ---- the policy against skills/ ----
        @{ Name = 'an existing skill with low-risk tools passes'; Check = 'policy'; Expect = 'pass' }
        @{ Name = 'a skill that is not in skills/ fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-VERSION'; Match = 'no-such-skill'
           OptionalSkills = @(@{ Name = 'no-such-skill'; MinVersion = '1.0.0'; Tools = @('nosuch.read') }) }
        @{ Name = 'a skill below its MinVersion fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-VERSION'; Match = 'below the SkillPolicy MinVersion 99.0.0'
           OptionalSkills = @(@{ Name = 'sentry'; MinVersion = '99.0.0'; Tools = @('sentry.get_issue') }) }
        @{ Name = 'a medium-risk tool in Tools fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-TOOLS'; Match = 'sentry.update_issue is medium risk'
           OptionalSkills = @(@{ Name = 'sentry'; MinVersion = '1.0.0'; Tools = @('sentry.get_issue', 'sentry.update_issue') }) }
        @{ Name = 'a high-risk tool in Tools fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-TOOLS'; Match = 'pagerduty.create_incident is high risk'
           OptionalSkills = @(@{ Name = 'pagerduty'; MinVersion = '1.0.0'; Tools = @('pagerduty.create_incident') }) }
        @{ Name = 'a tool the skill does not have fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-TOOLS'; Match = 'sentry.read_everything'
           OptionalSkills = @(@{ Name = 'sentry'; MinVersion = '1.0.0'; Tools = @('sentry.read_everything') }) }
        @{ Name = 'a tool of another skill fails'; Check = 'policy'; Expect = 'fail'; Rule = 'MAN-SKILL-TOOLS'; Match = 'pagerduty.list_incidents'
           OptionalSkills = @(@{ Name = 'sentry'; MinVersion = '1.0.0'; Tools = @('pagerduty.list_incidents') }) }
    )
}
