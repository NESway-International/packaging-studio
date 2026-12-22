"""Find Chrome, Chromium or Edge on macOS, Linux or Windows."""
import os,shutil,sys
from pathlib import Path
def find():
    env=os.environ.get('CHROME')
    if env:
        if Path(env).is_file(): return env
        sys.exit(f'CHROME is set to {env}, but there is no file there.')
    c=['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Chromium.app/Contents/MacOS/Chromium','/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge']
    for v in ('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA'):
        if os.environ.get(v): c+=[str(Path(os.environ[v])/x) for x in ('Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe')]
    c+=[shutil.which(n) for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser','chrome','msedge','microsoft-edge')]
    for x in c:
        if x and Path(x).is_file(): return x
    sys.exit('No Chrome, Chromium or Edge found. Install one, or set CHROME to its path.')
def flags():
    # containers often run as root, where Chrome refuses to start with its sandbox
    return ['--no-sandbox'] if hasattr(os,'geteuid') and os.geteuid()==0 else []
