# launcher.py
import os
import subprocess
import sys

def resource_path(relative_path):
    """ Get absolute path to resource for PyInstaller """
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def main():
    script_path = resource_path("mesoviva_main.py")
    print(f"Running: streamlit run {script_path}")
    try:
        subprocess.run(f'streamlit run "{script_path}"', shell=True)
    except Exception as e:
        print("Error launching Streamlit:", e)

    input("Press Enter to close this window...")

if __name__ == "__main__":
    main()
