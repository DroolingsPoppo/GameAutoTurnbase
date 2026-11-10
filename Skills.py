class Skills:
    def __init__(self):
        self.setskills = {"Fire Ball":1.5, "Magic Missile":1.2}
    def call_skill(self, n):
        """This method is reading all skills this game have & return"""
        return self.setskills[n]