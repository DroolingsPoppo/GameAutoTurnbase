from Player import Player
from Skills import Skills
import random
class GameAutoTurnbase:
    def __init__(self):
        self.player = Player()
        self.skills = Skills()
        self.keyskills = list(self.skills.setskills.keys())
    def trythis(self,n):
        if n >= 0:
            key = (self.keyskills[n])
            print(self.skills.setskills[key])
            self.trythis(n-1)
        else:
            print("End Pulling")
    def play(self):
        number = random.randint(1,2)#ลองเทส random
game = GameAutoTurnbase()
game.play()