# Quick Reference Commands

## Check Repository Status
```cmd
cd C:\Users\user\vscode-finder-repo
git status
git log --oneline
```

## View Remote Configuration
```cmd
git remote -v
```

## Add Remote (if not already added)
```cmd
git remote add origin https://github.com/YOUR_USERNAME/vscode-finder.git
```

## Change Remote URL (if wrong)
```cmd
git remote set-url origin https://github.com/YOUR_USERNAME/vscode-finder.git
```

## Push to GitHub
```cmd
git branch -M main
git push -u origin main
```

## Create Personal Access Token
1. Go to: https://github.com/settings/tokens
2. Click: "Generate new token (classic)"
3. Name: "VS Code Finder"
4. Scopes: Check `repo`
5. Generate and copy the token

## Future Updates
```cmd
# After making changes
git add .
git commit -m "Update description"
git push
```

## Create Release with Executable
1. Go to repository → Releases → New release
2. Tag: `v1.0.0`
3. Title: `VS Code Finder v1.0.0`
4. Upload: `VSCode_Finder.exe` from Downloads folder
5. Publish release

## Add Topics to Repository
Go to repository page → Add topics:
- python
- vscode
- visual-studio-code
- windows
- scanner
- utility
- pyinstaller
- installation-finder

## Clone Repository (on another machine)
```cmd
git clone https://github.com/YOUR_USERNAME/vscode-finder.git
```

## Repository URL Format
```
https://github.com/Hugoli0213/vscode-finder
```
