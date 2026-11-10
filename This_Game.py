from Player import Player
from Skills import Skills
class GameAutoTurnbase:
    def __init__(self):
        self.player = Player()
        self.skills = Skills()
        print (str(self.skills.call_skill()))