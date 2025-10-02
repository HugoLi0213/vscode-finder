@echo off
echo ================================================================================
echo   UPLOAD TO GITHUB - VS Code Finder Repository
echo ================================================================================
echo.
echo Current directory: %CD%
echo Git user: Hugoli0213
echo Git email: s12332146@gmail.com
echo.
echo ================================================================================
echo   STEP 1: Create Repository on GitHub
echo ================================================================================
echo.
echo 1. Open your browser and go to: https://github.com/new
echo 2. Repository name: vscode-finder
echo 3. Description: A powerful tool to find all VS Code installations on Windows
echo 4. Choose Public or Private
echo 5. DO NOT check "Initialize with README"
echo 6. Click "Create repository"
echo.
pause
echo.
echo ================================================================================
echo   STEP 2: Enter Your GitHub Username
echo ================================================================================
echo.
set /p GITHUB_USER="Enter your GitHub username (press Enter for 'Hugoli0213'): "
if "%GITHUB_USER%"=="" set GITHUB_USER=Hugoli0213
echo.
echo Using username: %GITHUB_USER%
echo Repository URL will be: https://github.com/%GITHUB_USER%/vscode-finder.git
echo.
pause
echo.
echo ================================================================================
echo   STEP 3: Adding Remote and Pushing to GitHub
echo ================================================================================
echo.
echo Running: git remote add origin https://github.com/%GITHUB_USER%/vscode-finder.git
git remote add origin https://github.com/%GITHUB_USER%/vscode-finder.git
if errorlevel 1 (
    echo.
    echo Remote already exists. Removing and re-adding...
    git remote remove origin
    git remote add origin https://github.com/%GITHUB_USER%/vscode-finder.git
)
echo.
echo Running: git branch -M main
git branch -M main
echo.
echo Running: git push -u origin main
echo.
echo ================================================================================
echo   IMPORTANT: GitHub Authentication
echo ================================================================================
echo.
echo When prompted:
echo   - Username: Your GitHub username
echo   - Password: Use a Personal Access Token (NOT your password!)
echo.
echo To create a token:
echo   1. Visit: https://github.com/settings/tokens
echo   2. Generate new token (classic)
echo   3. Check 'repo' scope
echo   4. Copy the token and paste it when asked for password
echo.
pause
echo.
git push -u origin main
echo.
if errorlevel 0 (
    echo ================================================================================
    echo   SUCCESS! Repository uploaded to GitHub
    echo ================================================================================
    echo.
    echo Your repository is now live at:
    echo https://github.com/%GITHUB_USER%/vscode-finder
    echo.
    echo Next steps:
    echo   1. Visit your repository URL
    echo   2. Add topics: python, vscode, windows, scanner
    echo   3. Create a release and upload VSCode_Finder.exe
    echo.
) else (
    echo ================================================================================
    echo   Upload Failed - Please Check Errors Above
    echo ================================================================================
    echo.
    echo Common issues:
    echo   - Repository not created on GitHub yet
    echo   - Authentication failed (use Personal Access Token)
    echo   - Wrong username in URL
    echo.
    echo See GITHUB_UPLOAD_GUIDE.md for detailed troubleshooting
    echo.
)
pause
