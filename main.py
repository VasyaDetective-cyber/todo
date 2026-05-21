import subprocess
import sys
from pathlib import Path

def main():
    path = Path(__file__).parent / "app.py"
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", str(path)])
    except KeyboardInterrupt:
        print("\nЗупинено.")

if __name__ == "__main__":
    main()