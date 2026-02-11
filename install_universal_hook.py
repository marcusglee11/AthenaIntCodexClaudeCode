import platform
from pathlib import Path


def install_hook():
    home = Path.home()
    system = platform.system()

    print("ATHENA SHELL ALIAS INSTALLER")
    print("============================")
    print("Note: This script configures shell aliases only. It does not integrate Claude/Codex hooks.")

    alias_cmd = 'alias start-agent="athena"'
    if system == "Windows":
        alias_cmd = 'Set-Alias -Name start-agent -Value athena'

    profiles = []

    if system == "Windows":
        profiles.append(home / "Documents" / "PowerShell" / "Microsoft.PowerShell_profile.ps1")
        profiles.append(home / "Documents" / "WindowsPowerShell" / "Microsoft.PowerShell_profile.ps1")

    profiles.extend([home / ".bashrc", home / ".zshrc", home / ".bash_profile"])

    installed = False
    for p in profiles:
        if p.exists():
            print(f"Found profile: {p}")
            try:
                content = p.read_text(encoding="utf-8")
                if "start-agent" in content:
                    print("  Already installed.")
                else:
                    with p.open("a", encoding="utf-8") as f:
                        f.write(f"\n# Athena Shell Alias\n{alias_cmd}\n")
                    print("  Installed alias 'start-agent'.")
                installed = True
            except Exception as e:
                print(f"  Failed to write: {e}")

    if not installed:
        print("No standard shell profiles found.")
        print("Ensure 'athena' is in PATH to use shell aliases.")


if __name__ == "__main__":
    install_hook()
