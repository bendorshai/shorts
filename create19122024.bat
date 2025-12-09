REM #@echo off 
setlocal enabledelayedexpansion

set SHOULD_OPEN=0
set APPEND_OVERRIDE=""

:: Check if --open or --append/--override flags are provided
for %%x in (%*) do (
    if %%x==--open set SHOULD_OPEN=1
    if %%x==--append set APPEND_OVERRIDE=append
    if %%x==--override set APPEND_OVERRIDE=override
)

if %1 == url (
    if exist C:\shorts\%2.bat (
        if %APPEND_OVERRIDE%=="" (
            echo "The command already exists. Append or Override? (a/o):"
            set /p APPEND_OVERRIDE=
            if /i "!APPEND_OVERRIDE!"=="a" set APPEND_OVERRIDE=append
            if /i "!APPEND_OVERRIDE!"=="o" set APPEND_OVERRIDE=override
            echo !APPEND_OVERRIDE!
            pause
            if /i not "!APPEND_OVERRIDE!" equ "append" if /i not "!APPEND_OVERRIDE!" equ "override" (
                echo Invalid option. Exiting.
                pause
            )
        )

        if "!APPEND_OVERRIDE!"=="append" (
            echo start chrome "%3" >> C:\shorts\%2.bat
        ) else if "!APPEND_OVERRIDE!"=="override" (
            echo chcp 65001 ^>nul > C:\shorts\%2.bat
            echo start chrome "%3" >> C:\shorts\%2.bat
        )
    ) else (
        echo chcp 65001 ^>nul > C:\shorts\%2.bat
        echo start chrome "%3" >> C:\shorts\%2.bat
    )

    if !SHOULD_OPEN! equ 1 (
        start "" /b cmd /c C:\shorts\%2.bat
        exit
    )
) else if %1 == folder (
    if exist C:\shorts\%2.bat (
        if %APPEND_OVERRIDE%=="" (
            echo "The command already exists. Append or Override? (a/o):"
            set /p APPEND_OVERRIDE=
            if /i "!APPEND_OVERRIDE!"=="a" set APPEND_OVERRIDE=append
            if /i "!APPEND_OVERRIDE!"=="o" set APPEND_OVERRIDE=override
            echo !APPEND_OVERRIDE!
            pause
            if /i not "!APPEND_OVERRIDE!" equ "append" if /i not "!APPEND_OVERRIDE!" equ "override" (
                echo Invalid option. Exiting.
                pause
            )
        )

        if "!APPEND_OVERRIDE!"=="append" (
            echo start explorer "%3" >> C:\shorts\%2.bat
        ) else if "!APPEND_OVERRIDE!"=="override" (
            echo chcp 65001 ^>nul > C:\shorts\%2.bat
            echo start explorer "%3" >> C:\shorts\%2.bat
        )
    ) else (
        echo chcp 65001 ^>nul > C:\shorts\%2.bat
        echo start explorer "%3" >> C:\shorts\%2.bat
    )

    if !SHOULD_OPEN! equ 1 (
        start "" /b cmd /c C:\shorts\%2.bat
        exit
    )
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
) else (
    echo "what?"
    pause
)

endlocal
