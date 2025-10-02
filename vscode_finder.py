"""
VS Code Installation Finder
Scans C: drive for all Visual Studio Code installations (standard, portable, Insiders)
and exports results with version information.
"""

import os
import json
import csv
from pathlib import Path
from datetime import datetime
import sys


def get_file_version(exe_path):
    """Extract version from Code.exe using product.json or file properties."""
    try:
        # Method 1: Check product.json (more reliable)
        product_json = Path(exe_path).parent.parent / "resources" / "app" / "product.json"
        if product_json.exists():
            with open(product_json, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('version', 'Unknown')
        
        # Method 2: Try Windows file version (requires pywin32)
        try:
            import win32api
            info = win32api.GetFileVersionInfo(str(exe_path), '\\')
            version = "%d.%d.%d.%d" % (
                info['FileVersionMS'] >> 16,
                info['FileVersionMS'] & 0xFFFF,
                info['FileVersionLS'] >> 16,
                info['FileVersionLS'] & 0xFFFF
            )
            return version
        except ImportError:
            pass
        
        return "Unknown (install pywin32 for detailed version)"
    except Exception as e:
        return f"Error: {str(e)}"


def get_install_type(path):
    """Determine if installation is Standard, Portable, or Insiders."""
    path_str = str(path).lower()
    if 'insiders' in path_str:
        return 'Insiders'
    elif 'vscode-win32-x64' in path_str or 'portable' in path_str:
        return 'Portable'
    elif 'microsoft vs code' in path_str:
        return 'Standard'
    else:
        return 'Unknown'


def get_folder_size(folder_path):
    """Calculate total size of VS Code installation folder."""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(folder_path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                except (OSError, FileNotFoundError):
                    pass
    except Exception:
        pass
    
    # Convert to MB
    return round(total_size / (1024 * 1024), 2)


def find_vscode_installations(drive='C:\\'):
    """
    Search for all VS Code installations on specified drive.
    Returns list of dictionaries with installation details.
    """
    print(f"🔍 Scanning {drive} for Visual Studio Code installations...")
    print("This may take a few minutes depending on drive size.\n")
    
    installations = []
    search_patterns = ['Code.exe', 'Code - Insiders.exe']
    
    # Common locations to check first (faster)
    common_paths = [
        Path(os.environ.get('LOCALAPPDATA', '')) / 'Programs' / 'Microsoft VS Code',
        Path(os.environ.get('LOCALAPPDATA', '')) / 'Programs' / 'Microsoft VS Code Insiders',
        Path(os.environ.get('ProgramFiles', 'C:\\Program Files')) / 'Microsoft VS Code',
        Path(os.environ.get('ProgramFiles(x86)', 'C:\\Program Files (x86)')) / 'Microsoft VS Code',
    ]
    
    print("📂 Checking common installation paths...")
    for common_path in common_paths:
        for pattern in search_patterns:
            exe_path = common_path / pattern
            if exe_path.exists():
                print(f"  ✓ Found: {exe_path}")
                version = get_file_version(exe_path)
                install_type = get_install_type(exe_path)
                folder_size = get_folder_size(common_path)
                
                installations.append({
                    'path': str(exe_path),
                    'folder': str(common_path),
                    'version': version,
                    'type': install_type,
                    'size_mb': folder_size,
                    'modified': datetime.fromtimestamp(exe_path.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                })
    
    # Full drive scan for portable/custom installations
    print(f"\n🔎 Performing full drive scan of {drive}...")
    print("   (This will find portable and custom installations)\n")
    
    try:
        for root, dirs, files in os.walk(drive):
            # Skip system folders to speed up
            dirs[:] = [d for d in dirs if d.lower() not in [
                'windows', '$recycle.bin', 'system volume information', 
                '$windows.~bt', 'perflogs', 'recovery'
            ]]
            
            for pattern in search_patterns:
                if pattern in files:
                    exe_path = Path(root) / pattern
                    
                    # Skip if already found
                    if any(inst['path'] == str(exe_path) for inst in installations):
                        continue
                    
                    print(f"  ✓ Found: {exe_path}")
                    version = get_file_version(exe_path)
                    install_type = get_install_type(exe_path)
                    parent_folder = exe_path.parent
                    folder_size = get_folder_size(parent_folder)
                    
                    installations.append({
                        'path': str(exe_path),
                        'folder': str(parent_folder),
                        'version': version,
                        'type': install_type,
                        'size_mb': folder_size,
                        'modified': datetime.fromtimestamp(exe_path.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                    })
    
    except PermissionError as e:
        print(f"⚠️  Permission denied accessing some folders (this is normal): {e}")
    except Exception as e:
        print(f"⚠️  Error during scan: {e}")
    
    return installations


def export_results(installations, base_filename='vscode_installations'):
    """Export results to TXT, CSV, and JSON formats."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Get user directory for saving files
    save_dir = Path.home()
    
    # TXT Report
    txt_file = save_dir / f"{base_filename}_{timestamp}.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("VISUAL STUDIO CODE INSTALLATIONS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"Total installations found: {len(installations)}\n\n")
        
        for idx, inst in enumerate(installations, 1):
            f.write(f"\n[{idx}] {inst['type']} Installation\n")
            f.write("-" * 80 + "\n")
            f.write(f"Executable:  {inst['path']}\n")
            f.write(f"Folder:      {inst['folder']}\n")
            f.write(f"Version:     {inst['version']}\n")
            f.write(f"Size:        {inst['size_mb']} MB\n")
            f.write(f"Modified:    {inst['modified']}\n")
    
    # CSV Export
    csv_file = save_dir / f"{base_filename}_{timestamp}.csv"
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['type', 'path', 'folder', 'version', 'size_mb', 'modified'])
        writer.writeheader()
        writer.writerows(installations)
    
    # JSON Export
    json_file = save_dir / f"{base_filename}_{timestamp}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump({
            'scan_date': datetime.now().isoformat(),
            'total_found': len(installations),
            'installations': installations
        }, f, indent=2)
    
    return str(txt_file), str(csv_file), str(json_file)


def main():
    print("\n" + "=" * 80)
    print("  VS CODE INSTALLATION FINDER")
    print("=" * 80 + "\n")
    
    # Find all installations
    installations = find_vscode_installations('C:\\')
    
    if not installations:
        print("\n❌ No VS Code installations found on C: drive.")
        return
    
    # Display summary
    print("\n" + "=" * 80)
    print(f"✅ FOUND {len(installations)} VS CODE INSTALLATION(S)")
    print("=" * 80 + "\n")
    
    for idx, inst in enumerate(installations, 1):
        print(f"[{idx}] {inst['type']} - Version {inst['version']}")
        print(f"    📁 {inst['folder']}")
        print(f"    💾 Size: {inst['size_mb']} MB")
        print(f"    📅 Modified: {inst['modified']}")
        print()
    
    # Export results
    print("💾 Exporting results...")
    txt_file, csv_file, json_file = export_results(installations)
    
    print("\n" + "=" * 80)
    print("📊 RESULTS EXPORTED TO:")
    print("=" * 80)
    print(f"  📄 Text Report: {txt_file}")
    print(f"  📊 CSV File:    {csv_file}")
    print(f"  📋 JSON File:   {json_file}")
    print("\n✅ Scan complete!\n")
    
    # Summary statistics
    total_size = sum(inst['size_mb'] for inst in installations)
    print(f"📈 Total disk space used: {total_size:.2f} MB ({total_size/1024:.2f} GB)")
    
    types_count = {}
    for inst in installations:
        types_count[inst['type']] = types_count.get(inst['type'], 0) + 1
    
    print(f"📦 Installation types:")
    for install_type, count in types_count.items():
        print(f"   - {install_type}: {count}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Scan cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
