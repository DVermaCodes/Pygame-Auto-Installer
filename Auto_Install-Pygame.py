import subprocess
import sys

def install(Package):
    try:
        __import__(Package)
        print(f'{Package} is already installed in the system')

    except ImportError:
        print(f'{Package} is not installed/found\n Installing...')

        subprocess.check_call([sys.executable, '-m', 'pip', 'install', Package])
        print(f'{Package} is installed successfully!')

install('pygame')