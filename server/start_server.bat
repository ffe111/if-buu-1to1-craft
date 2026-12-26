@echo off
setlocal
title IF-BUU 1:1 Open House Minecraft Server
pushd "%~dp0" || exit /b 1

where java >nul 2>&1
if errorlevel 1 (
    echo Java was not found. Install Java 21 and reopen your terminal.
    goto :setup_required
)
if not exist paper.jar (
    echo paper.jar was not found. Run py -3 server/setup_server.py from the project folder.
    goto :setup_required
)
if not exist eula.txt (
    echo Read https://www.minecraft.net/eula and follow the README to accept it in server\eula.txt.
    goto :setup_required
)

echo Starting PaperMC Server (Java + Bedrock via GeyserMC + BlueMap 3D Web)...
java -Xms2G -Xmx4G -XX:+UseG1GC -jar paper.jar --nogui
set "server_exit=%errorlevel%"
popd
pause
exit /b %server_exit%

:setup_required
popd
pause
exit /b 1
