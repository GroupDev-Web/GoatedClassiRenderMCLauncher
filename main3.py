import subprocess
import sys

print("Please press any key to launch the launcher of the launcher of the launcher of ClassiRenderMC.")
class Launcher:    
    
    def __init__(self, amountTilGame):
        self.amountTilGame = amountTilGame
    #def name()
            
    def beLauncher(self):
        if self.amountTilGame != 1:
            print("Are you sure you want to launch the game")
        if self.amountTilGame == 1:
            subprocess.run(["python", "main.py"])

launch = Launcher(int(sys.argv[1]))
launch.beLauncher()