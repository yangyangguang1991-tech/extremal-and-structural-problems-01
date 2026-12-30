param([switch]$Relax,[switch]$Sharp)
$ErrorActionPreference='Stop'
if($Sharp -and $Relax){ throw 'Choose just one threshold' }
$loss=if($Sharp){33}elseif($Relax){1}else{0}
$end=if($Sharp){2047}else{1023}
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '173-margin.cs') -Encoding UTF8 -Raw) -CompilerOptions '/optimize+ /checked+'
foreach($q in 7..$end){
   [Margin173]::Run($q,$loss)
   if(($q % 100) -eq 0){[Console]::Error.WriteLine($q)}
}
