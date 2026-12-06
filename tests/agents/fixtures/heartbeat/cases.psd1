# Cases for Test-HeartbeatMd (build/AgentLint.psm1): HB-FRONTMATTER, HB-TOOLS and HB-BODY, run by section G of
# tests/agents/Test-AgentPackages.ps1 through Invoke-AgentLintFixtures (suite 'heartbeat').
#
# Each case is the text of one HEARTBEAT.md (Lines, joined with LF). SkillTools lists the skill tools the agent
# may use (default none). Expect 'pass' means no issue; 'fail' needs an issue with Rule whose message contains
# Match (an ordinal substring), so each case pins the branch it names.
# family/ holds the pulse fixture family (a Heartbeat agent and a sibling) for the layout, budget and manifest
# cases that need a whole family.
@{
    Cases = @(
        @{ Name = 'valid'; Expect = 'pass'
           Lines = @('---', 'tools:', '  - memory.write', '  - web.search', '  - web.scrape', '---',
                     'Use memory.search to list the watched pages. With none, reply HEARTBEAT_OK.',
                     'Read each page with web.scrape and record each change once with memory.write.',
                     'Never call message.send or info.request: the reply itself is the alert.', '') }
        @{ Name = 'missing HEARTBEAT_OK'; Expect = 'fail'; Rule = 'HB-BODY'; Match = 'the body must say when to reply HEARTBEAT_OK'
           Lines = @('---', 'tools:', '  - web.scrape', '---', 'Read each watched page with web.scrape and report what changed.', '') }
        @{ Name = 'empty body'; Expect = 'fail'; Rule = 'HB-BODY'; Match = 'the body is empty'
           Lines = @('---', 'tools:', '  - web.scrape', '---', '') }
        @{ Name = 'restricted tool'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is restricted and never runs'
           Lines = @('---', 'tools:', '  - workflow.trigger', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'restricted core tool'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is restricted and never runs'
           Lines = @('---', 'tools:', '  - message.send', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'core duplicate'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is already in the heartbeat core'
           Lines = @('---', 'tools:', '  - memory.search', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'edit tool'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is an edit tool'
           Lines = @('---', 'tools:', '  - fs.edit', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'not a heartbeat tool'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is not a heartbeat tool'
           Lines = @('---', 'tools:', '  - fs.read', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'removed in v3'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is removed in Sophon v3'
           Lines = @('---', 'tools:', '  - memory.link', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'seven tools'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'at most 6'
           Lines = @('---', 'tools:', '  - memory.write', '  - memory.list', '  - web.search', '  - web.scrape', '  - web.feed',
                     '  - document.search', '  - document.read', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'declared twice'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'is declared twice'
           Lines = @('---', 'tools:', '  - web.scrape', '  - web.scrape', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'skill tool of the agent'; Expect = 'pass'; SkillTools = @('craft.read')
           Lines = @('---', 'tools:', '  - craft.read', '---', 'Read the watch topic with craft.read. Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'skill tool of another agent'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'craft.read is not a heartbeat tool'
           Lines = @('---', 'tools:', '  - craft.read', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'body names an undeclared tool'; Expect = 'fail'; Rule = 'HB-BODY'; Match = 'the body names document.read, which is neither declared'
           Lines = @('---', 'tools:', '  - web.scrape', '---', 'Open the notes with document.read first. Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'negated line names an undeclared tool'; Expect = 'pass'
           Lines = @('---', 'tools:', '  - web.scrape', '---', 'Read pages with web.scrape. Never edit files or call os.execute.', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'no frontmatter'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'line 1 must be exactly'
           Lines = @('Read pages with web.scrape. Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'frontmatter not closed'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'no closing'
           Lines = @('---', 'tools:', '  - web.scrape', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'inline tool list'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'inline lists are not allowed'
           Lines = @('---', 'tools: [web.scrape]', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'another frontmatter key'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'only a "tools:" key is allowed'
           Lines = @('---', 'tools:', '  - web.scrape', 'pins:', '  - web.search', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'tools without items'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'has no list items'
           Lines = @('---', 'tools:', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'medium-risk skill tool of the agent'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'airtable.create_record is medium risk'
           SkillTools = @('airtable.create_record')
           Lines = @('---', 'tools:', '  - airtable.create_record', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'high-risk skill tool of the agent'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'databricks.execute_sql is high risk'
           SkillTools = @('databricks.execute_sql')
           Lines = @('---', 'tools:', '  - databricks.execute_sql', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'denied tool'; Expect = 'fail'; Rule = 'HB-TOOLS'; Match = 'web.fetch is not a Sophon tool'
           Lines = @('---', 'tools:', '  - web.fetch', '---', 'Nothing to do: reply HEARTBEAT_OK.', '') }
        @{ Name = 'blank line in the frontmatter'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'blank lines are not allowed'
           Lines = @('---', 'tools:', '', '  - web.scrape', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'list item before tools'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'a list item belongs under "tools:"'
           Lines = @('---', '  - web.scrape', 'tools:', '  - web.search', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'tools not the first line'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = '"tools:" must be the first frontmatter line'
           Lines = @('---', '# watch list', 'tools:', '  - web.scrape', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'tools given twice'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'a second "tools:" key'
           Lines = @('---', 'tools:', '  - web.scrape', 'tools:', '  - web.search', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'no tools key'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'the frontmatter must declare "tools:"'
           Lines = @('---', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
        @{ Name = 'item without its dash'; Expect = 'fail'; Rule = 'HB-FRONTMATTER'; Match = 'does not match the HEARTBEAT.md frontmatter grammar'
           Lines = @('---', 'tools:', '    web.scrape', '---', 'Nothing new: reply HEARTBEAT_OK.', '') }
    )
}
