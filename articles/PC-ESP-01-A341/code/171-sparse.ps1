param([string]$Mode="cycles",[int]$Lo=19,[int]$Hi=20,[int]$Jobs=4,[int]$Min=39,[int]$Max=164999)
$ErrorActionPreference='Stop'
Add-Type -TypeDefinition (Get-Content -LiteralPath (Join-Path $PSScriptRoot '171-sparse.cs') -Raw -Encoding UTF8) -CompilerOptions '/optimize+'
if($Mode -eq 'cycles'){
  $lines=Get-Content -LiteralPath (Join-Path $PSScriptRoot '171-seeds.jsonl') -Encoding UTF8 | Where-Object{$_ -match '^\{"q":(\d+)' -and [int]$Matches[1] -ge $Min -and [int]$Matches[1] -le $Max}
}elseif($Mode -eq 'direct'){
  $lines=foreach($q in $Min..$Max){'{"q":'+$q+'}'}
}else{throw 'unknown mode'}
$lines=[string[]]@($lines)
$watch = [Diagnostics.Stopwatch]::StartNew()
for($i=0;$i -lt $lines.Length;$i+=24){
    $end=[Math]::Min($i+23,$lines.Length-1)
    $block=[Sparse171]::Execute($lines[$i..$end],$Lo,$Hi,$Jobs)
    foreach($line in $block){Write-Output $line}
    [Console]::Error.WriteLine("rows="+($end+1)+"  seconds="+[int]$watch.Elapsed.TotalSeconds)
}
