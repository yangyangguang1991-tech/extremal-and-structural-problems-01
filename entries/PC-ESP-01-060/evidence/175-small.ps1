$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '175-small.cs') -Encoding UTF8 -Raw) -CompilerOptions '/optimize+ /checked+'
for($q=8;$q -le 4096;$q+=2){
  [Even175]::Run($q)
  if($q%512 -eq 0){[Console]::Error.WriteLine($q)}
}
