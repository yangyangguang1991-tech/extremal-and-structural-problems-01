$ErrorActionPreference = 'Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '176-joint.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+ /checked+'
for ($q = 9; $q -lt 4096; $q += 6) {
    [Joint176]::Run($q)
}
