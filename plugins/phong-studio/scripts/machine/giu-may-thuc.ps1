# Keep the PC from idle sleep while the team runs (owner, 2026-10-20: a 5 h 20 min sleep froze every agent).
# It asks Windows not to idle-sleep for as long as this script runs. It changes no power settings, needs no admin,
# and stops by itself after -Hours (default 10). The screen may still turn off; closing the lid or pressing
# Sleep still sleeps the PC. Stop it early with the conductor's TaskStop, or by closing its window.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File <plugin>\scripts\machine\giu-may-thuc.ps1 [-Hours 10]
param([double]$Hours = 10)

Add-Type -Namespace KeepAwake -Name Native -MemberDefinition @'
[System.Runtime.InteropServices.DllImport("kernel32.dll")]
public static extern uint SetThreadExecutionState(uint esFlags);
'@

$ES_CONTINUOUS = [uint32]2147483648      # 0x80000000
$ES_SYSTEM_REQUIRED = [uint32]1           # 0x00000001
$flags = $ES_CONTINUOUS -bor $ES_SYSTEM_REQUIRED
$end = (Get-Date).AddHours($Hours)
Write-Output ("Keeping the PC awake until {0:HH:mm} (idle sleep blocked; lid close or Sleep still sleeps)." -f $end)
try {
  while ((Get-Date) -lt $end) {
    [void][KeepAwake.Native]::SetThreadExecutionState($flags)
    Start-Sleep -Seconds 60
  }
} finally {
  [void][KeepAwake.Native]::SetThreadExecutionState($ES_CONTINUOUS)   # back to normal
  Write-Output 'Keep-awake ended: normal sleep settings apply again.'
}
