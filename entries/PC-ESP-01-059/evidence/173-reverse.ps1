param([int]$Lo=7,[int]$Hi=2047)
$ErrorActionPreference='Stop'
if($Lo -lt 7 -or $Hi -gt 2047 -or $Lo -gt $Hi){throw 'range'}
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '173-reverse.cs') -Encoding UTF8 -Raw) -CompilerOptions '/optimize+ /checked+'
foreach($q in $Lo..$Hi){
    [InverseRows173]::Check($q)
    if(($q % 100) -eq 0){[Console]::Error.WriteLine($q)}
}
