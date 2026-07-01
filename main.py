import subprocess
from pathlib import Path
REPO = "https://github.com/Astro-Tech-Inc/ClassiRenderMC-Assets"
API_URL = f"https://api.github.com/repos/{REPO}/commits?per_page=1"
SETTINGS_FILE = "settings.json"
DIR = "./ClassiRenderMC-Assets"
print("What should your username be?")
username = input()
reinstalling = False
subprocess.run(["python", "-m", "pip", "install", "panda3d"])
subprocess.run(["winget", "install", "id", "Git.Git", "-e", "--source", "winget"])
folder = Path(DIR)
if not folder.is_dir():
    reinstalling = True
else:
    local = subprocess.check_output(["git", "rev-parse", "HEAD"],cwd=DIR, text=True).strip()
    remote = subprocess.check_output(["git", "ls-remote", "origin", "HEAD"],cwd=DIR, text=True).split()[0]
    if not local == remote:
        print("There is an update available. If you type 1, the program will update your game, however, your settings will reset. Else, press any key.")
        input = input()
        if input == "1":
            subprocess.run(["cmd", "/c", "rmdir", "/s", "/q", "ClassiRenderMC-Assets"])
            reinstalling = True
if reinstalling == True:
    subprocess.run(["git", "clone", REPO])
subprocess.run(["python", "./ClassiRenderMC-Assets/main.py", "--username", username])
