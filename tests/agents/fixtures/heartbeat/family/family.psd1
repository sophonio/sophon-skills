# Test fixture (tests/agents/Test-AgentPackages.ps1 section L): a family with one Heartbeat agent that may also
# name workflow.create (a per-agent AllowRestrictedMentions), and a sibling with neither.
# Data only: loaded with Import-PowerShellDataFile.
@{
  Id = 'pulse'
  FamilyMajor = 1
  FamilyVersion = '1.0.0'
  SophonCli = '^2\.2\.\d+'
  MinSophonVersion = '2.2.0'
  Author = 'Buildersoft LLC'
  License = 'MIT'
  Category = 'automation'
  RequiredTag = 'pulse'
  Lead = 'pulse-watcher'
  ReadmeCaps = @{ Lead = 12288; Other = 12288 }
  Values = @{}
  AllowedHosts = @(
    'sophon.buildersoft.io',
    'marketplace.sophon.buildersoft.io',
    'github.com'
  )
  Credits = @{}
  Agents = @(
    @{
      Id = 'pulse-helper'
      DisplayName = 'Pulse Helper'
      SoulCap = 8192
      Writer = $false
      SubAgents = @{ enabled = $false; maxDepth = 0 }
      Effort = 'default'
      Fragments = @(
        '01-pulse-rules'
      )
      Credits = @()
    }
    @{
      Id = 'pulse-watcher'
      DisplayName = 'Pulse Watcher'
      SoulCap = 8192
      Writer = $false
      SubAgents = @{ enabled = $false; maxDepth = 0 }
      Effort = 'default'
      Fragments = @(
        '01-pulse-rules'
      )
      Credits = @()
      Heartbeat = $true
      AllowRestrictedMentions = @('workflow.create')
    }
  )
}
