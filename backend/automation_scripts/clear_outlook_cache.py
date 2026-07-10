import os
import shutil
import platform

def clear_outlook_cache():
    """Clears Outlook cache for the current user."""
    if platform.system() == 'Windows':
        cache_path = os.path.expandvars(r'%LOCALAPPDATA%\\Microsoft\\Outlook')
        if os.path.exists(cache_path):
            for item in os.listdir(cache_path):
                item_path = os.path.join(cache_path, item)
                try:
                    if os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                    else:
                        os.remove(item_path)
                except Exception as e:
                    print(f"Error deleting {item_path}: {e}")
    else:
        print("Outlook cache clearing is only implemented for Windows.")

if __name__ == "__main__":
    clear_outlook_cache() 