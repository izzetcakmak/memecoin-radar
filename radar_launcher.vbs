' Memecoin Radar - gizli baslatici (konsol penceresi acmaz)
Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "C:\Users\Monster\memecoin-radar"
' pythonw.exe konsol penceresi acmadan calistirir
WshShell.Run """C:\Python314\pythonw.exe"" -X utf8 ""C:\Users\Monster\memecoin-radar\main.py""", 0, False
