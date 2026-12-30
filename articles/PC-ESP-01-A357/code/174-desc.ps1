param([int]$First=7,[int]$Last=4096)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '174-desc.cs') -Encoding UTF8 -Raw) -CompilerOptions '/optimize+ /checked+'
foreach($q in $First..$Last){
  [Desc174]::Run($q)
  if($q%256 -eq 0){[Console]::Error.WriteLine($q)}
}
