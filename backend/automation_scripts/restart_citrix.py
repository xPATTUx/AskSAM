import subprocess
import platform

def restart_citrix():
    """Restarts the Citrix client application."""
    if platform.system() == 'Windows':
        subprocess.run(["taskkill", "/IM", "wfcrun32.exe", "/F"], check=False)
        subprocess.run(["start", "CitrixReceiver.exe"], shell=True, check=False)
    else:
        # For Linux/Mac, adjust as needed
        subprocess.run(["pkill", "-f", "citrix"], check=False)
        subprocess.run(["open", "/Applications/Citrix Workspace.app"], check=False)

if __name__ == "__main__":
    restart_citrix() 