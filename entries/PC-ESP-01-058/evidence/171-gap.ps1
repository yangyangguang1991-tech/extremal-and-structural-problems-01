param([int]$D=3500,[int]$H=3)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '171-gap.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+'
[Gap171]::new($D,$H).Run()
