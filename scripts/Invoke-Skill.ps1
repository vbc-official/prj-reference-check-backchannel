<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-reference-check-backchannel.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-reference-check-backchannel'
)

$ErrorActionPreference = 'Stop'
$SkillId = '433'
$SkillSlug = 'prj-reference-check-backchannel'
$RepoUrl = 'https://github.com/vbc-official/prj-reference-check-backchannel.git'

$RequiredInputs = @(
    @{ Field = 'Candidate Consent & Reference List'; Detail = '2-3 references provided by the candidate (ideally former managers and peers) plus consent for any additional outreach.' },
    @{ Field = 'Role Scorecard & Debrief Hypotheses'; Detail = 'Specific strengths to confirm and 1-2 yellow flags or questions from interviews.' },
    @{ Field = 'Target Role Context'; Detail = 'Team environment, pace, ambiguity level, and management style of the hiring manager.' },
    @{ Field = 'Legal/HR Compliance Rules'; Detail = 'Local employment law constraints on permissible reference questions.' }
)
$Checklist = @(
    'Consent confirmation log and referee relationship matrix.',
    'Structured 20-minute Reference Call Script with debrief-tailored probes.',
    'Reference Synthesis Memo (confirmed strengths, flagged risks, onboarding recommendations).',
    'Final hiring decision sign-off.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Running High-Signal Candidate Reference Checks That Predict Success'
            Category = 'Operations, Projects & Leadership'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
