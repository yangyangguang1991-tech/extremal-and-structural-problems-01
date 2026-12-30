param([int[]]$Periods,[int]$Goal=17,[int]$Jobs=4)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '171-sieve.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+'
$watch = [Diagnostics.Stopwatch]::StartNew()
for($i=0;$i -lt $Periods.Length;$i+=12){
    $end=[Math]::Min($i+11,$Periods.Length-1)
    $block=[Sieve171]::Execute($Periods[$i..$end],$Goal,$Jobs)
    foreach($line in $block){Write-Output $line}
    [Console]::Error.WriteLine("q="+$Periods[$end]+"  seconds="+[int]$watch.Elapsed.TotalSeconds)
}
