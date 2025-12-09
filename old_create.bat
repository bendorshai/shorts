REM #@echo off 
setlocal enabledelayedexpansion


if %1 == url (
	echo chcp 65001 ^>nul > C:\shorts\%2.bat
	echo start chrome "%3" >> C:\shorts\%2.bat
	start C:\shorts\%2.bat && exit
) else if %1 == addurl (
	echo start chrome "%3" >> C:\shorts\%2.bat
	start C:\shorts\%2.bat && exit
) else if %1 == folder (
	echo chcp 65001 ^>nul > C:\shorts\%2.bat
	echo start explorer "%3" >> C:\shorts\%2.bat
) else if %1 == addfolder (
	echo start explorer "%3" >> C:\shorts\%2.bat
) else if %1 == clip (
	echo node c:\shorts\clipboarder\index.js %3 > c:\shorts\%2.bat
) else if %1 == union (
	set NEW_COMMAND=%2

	:: override file
	echo. > C:\shorts\!NEW_COMMAND!.bat

	:: from third till end	
	set counter=0
	for %%x in (%*) do (
		if !counter! gtr 1 (
			echo start %%~x >> C:\shorts\!NEW_COMMAND!.bat
		)
		set /a counter+=1
	)	
	pause
) else (echo "what?" && pause)

endlocal

