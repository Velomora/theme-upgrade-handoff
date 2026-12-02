Get-CimInstance Win32_Process -Filter "name='python.exe'" | ForEach-Object { "{0} {1}" -f $_.ProcessId, $_.CommandLine }
