@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

set "COMMANDS_PATH=c:\shorts\custom-commands"
set "APP_COMMANDS_PATH=c:\shorts\app-commands"
set "ETC_COMMANDS_PATH=c:\shorts\etc-commands"

echo ========================================
echo PATH Environment Variable Installer
echo ========================================
echo.
echo Adding the following paths to PATH:
echo   - %COMMANDS_PATH%
echo   - %APP_COMMANDS_PATH%
echo   - %ETC_COMMANDS_PATH%
echo.

:: Check for admin privileges
net session >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Not running as administrator.
    echo System PATH changes require administrator privileges.
    echo User PATH will be updated, but system PATH will be skipped.
    echo.
    set "UPDATE_SYSTEM=0"
) else (
    echo Running with administrator privileges.
    echo Both user and system PATH will be updated.
    echo.
    set "UPDATE_SYSTEM=1"
)

:: Add all three paths to User PATH
call :AddPathToRegistry "HKCU\Environment" "%COMMANDS_PATH%" "User"
call :AddPathToRegistry "HKCU\Environment" "%APP_COMMANDS_PATH%" "User"
call :AddPathToRegistry "HKCU\Environment" "%ETC_COMMANDS_PATH%" "User"

:: Add all three paths to System PATH (if admin)
if "!UPDATE_SYSTEM!"=="1" (
    call :AddPathToRegistry "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" "%COMMANDS_PATH%" "System"
    call :AddPathToRegistry "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" "%APP_COMMANDS_PATH%" "System"
    call :AddPathToRegistry "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" "%ETC_COMMANDS_PATH%" "System"
) else (
    echo.
    echo Skipping System PATH updates (requires administrator privileges).
    echo To update System PATH, please run this script as administrator.
)

:: Also add to current session
set "PATH=%PATH%;%COMMANDS_PATH%;%APP_COMMANDS_PATH%;%ETC_COMMANDS_PATH%"

echo.
echo ========================================
echo Installation complete!
echo ========================================
echo.
echo Note: You may need to restart your terminal or log out and back in
echo       for the PATH changes to take effect in new sessions.
echo.
pause
exit /b 0

:AddPathToRegistry
set "REG_KEY=%~1"
set "PATH_TO_ADD=%~2"
set "PATH_TYPE=%~3"

:: Get the current PATH from registry
set "CURRENT_PATH="
for /f "tokens=2*" %%A in ('reg query "%REG_KEY%" /v PATH 2^>nul') do set "CURRENT_PATH=%%B"

:: Check if PATH exists in registry
if "!CURRENT_PATH!"=="" (
    :: PATH doesn't exist, create it
    echo [!PATH_TYPE! PATH] Creating new PATH entry...
    reg add "%REG_KEY%" /v PATH /t REG_EXPAND_SZ /d "!PATH_TO_ADD!" /f
    set "REG_ERROR=!ERRORLEVEL!"
    if !REG_ERROR! EQU 0 (
        echo [!PATH_TYPE! PATH] Successfully created PATH with !PATH_TO_ADD!
        :: If this is a system PATH change, broadcast the change
        if "!PATH_TYPE!"=="System" (
            call :BroadcastEnvironmentChange
        )
    ) else (
        echo [!PATH_TYPE! PATH] ERROR: Failed to create PATH. Error code: !REG_ERROR!
        echo [!PATH_TYPE! PATH] Registry key: %REG_KEY%
        if "!PATH_TYPE!"=="System" (
            echo [!PATH_TYPE! PATH] Make sure you are running as Administrator.
            echo [!PATH_TYPE! PATH] Right-click install.bat and select "Run as administrator"
        )
    )
    goto :eof
)

:: Check for exact path match with semicolon delimiters
:: Normalize PATH by adding semicolons at start and end for easier matching
set "NORMALIZED_PATH=;!CURRENT_PATH!;"
set "SEARCH_PATTERN=;!PATH_TO_ADD!;"

:: Check if path exists in middle (with semicolons on both sides)
echo !NORMALIZED_PATH! | findstr /C:"!SEARCH_PATTERN!" >nul
if !ERRORLEVEL! EQU 0 (
    echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH. Skipping.
    goto :eof
)

:: Check if path is at the start (followed by semicolon or is the only entry)
set "CHECK_START=!CURRENT_PATH!"
if "!CHECK_START!"=="!PATH_TO_ADD!" (
    echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH ^(only entry^). Skipping.
    goto :eof
)
set "PATH_LEN=0"
:calc_len
if not "!PATH_TO_ADD:~%PATH_LEN%!"=="" set /a PATH_LEN+=1 & goto calc_len
if "!CHECK_START:~0,%PATH_LEN%!"=="!PATH_TO_ADD!" (
    set "NEXT_CHAR=!CHECK_START:~%PATH_LEN%,1!"
    if "!NEXT_CHAR!"=="" (
        echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH ^(only entry^). Skipping.
        goto :eof
    )
    if "!NEXT_CHAR!"==";" (
        echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH ^(at start^). Skipping.
        goto :eof
    )
)

:: Check if path is at the end (preceded by semicolon or is the only entry)
set "CURRENT_LEN=0"
:calc_current_len
if not "!CURRENT_PATH:~%CURRENT_LEN%!"=="" set /a CURRENT_LEN+=1 & goto calc_current_len
set /a OFFSET=!CURRENT_LEN!-!PATH_LEN!
if !OFFSET! GEQ 0 (
    if "!CURRENT_PATH:~!OFFSET!!"=="!PATH_TO_ADD!" (
        if !OFFSET! EQU 0 (
            echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH ^(only entry^). Skipping.
            goto :eof
        )
        set "BEFORE_END=!CURRENT_PATH:~0,!OFFSET!!"
        if "!BEFORE_END:~-1!"==";" (
            echo [!PATH_TYPE! PATH] !PATH_TO_ADD! is already in PATH ^(at end^). Skipping.
            goto :eof
        )
    )
)

:: Path doesn't exist, append to it
set "NEW_PATH=!CURRENT_PATH!;!PATH_TO_ADD!"
echo [!PATH_TYPE! PATH] Attempting to write to registry...
reg add "%REG_KEY%" /v PATH /t REG_EXPAND_SZ /d "!NEW_PATH!" /f
set "REG_ERROR=!ERRORLEVEL!"
if !REG_ERROR! EQU 0 (
    :: Verify the write was successful
    set "VERIFY_PATH="
    for /f "tokens=2*" %%A in ('reg query "%REG_KEY%" /v PATH 2^>nul') do set "VERIFY_PATH=%%B"
    echo !VERIFY_PATH! | findstr /C:"!PATH_TO_ADD!" >nul
    if !ERRORLEVEL! EQU 0 (
        echo [!PATH_TYPE! PATH] Successfully added !PATH_TO_ADD! to PATH.
        :: If this is a system PATH change, broadcast the change
        if "!PATH_TYPE!"=="System" (
            call :BroadcastEnvironmentChange
        )
    ) else (
        echo [!PATH_TYPE! PATH] WARNING: Registry write succeeded but path not found in verification.
    )
) else (
    echo [!PATH_TYPE! PATH] ERROR: Failed to update PATH. Error code: !REG_ERROR!
    echo [!PATH_TYPE! PATH] Registry key: %REG_KEY%
    if "!PATH_TYPE!"=="System" (
        echo [!PATH_TYPE! PATH] Make sure you are running as Administrator.
        echo [!PATH_TYPE! PATH] Right-click install.bat and select "Run as administrator"
    )
)
goto :eof

:BroadcastEnvironmentChange
:: Broadcast WM_SETTINGCHANGE message to notify Windows of environment variable change
:: This ensures the change takes effect in new processes without requiring a reboot
powershell -NoProfile -Command "Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport(\"user32.dll\", SetLastError=true, CharSet=CharSet.Auto)] public static extern IntPtr SendMessage(IntPtr hWnd, uint Msg, IntPtr wParam, string lParam); }'; $HWND_BROADCAST = [IntPtr]0xFFFF; $WM_SETTINGCHANGE = 0x001A; [Win32]::SendMessage($HWND_BROADCAST, $WM_SETTINGCHANGE, [IntPtr]::Zero, 'Environment')" >nul 2>&1
goto :eof
