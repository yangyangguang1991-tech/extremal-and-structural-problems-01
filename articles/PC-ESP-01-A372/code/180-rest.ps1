param([int]$First=7,[int]$Last=8192,[int]$Workers=2)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '180-one.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+ /checked+'
for($i=$First;$i -le $Last;$i+=192) {
   $stop=[Math]::Min($i+191,$Last)
   [One180]::Complement($i,$stop,$Workers)
   [Console]::Error.WriteLine("Finished through $stop")
}
