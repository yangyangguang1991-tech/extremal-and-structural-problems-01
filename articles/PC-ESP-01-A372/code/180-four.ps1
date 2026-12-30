param([int]$First=7,[int]$Last=8192,[int]$Workers=4)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '180-four.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+ /checked+'
for($i=$First;$i -le $Last;$i+=192) {
   $stop=[Math]::Min($i+191,$Last)
   [Four180]::Range($i,$stop,$Workers)
   [Console]::Error.WriteLine("Finished through $stop")
}
