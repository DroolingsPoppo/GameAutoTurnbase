from game_scripts.Enemies.Enemy import Enemy
import random as r
class Monster001(Enemy):
    def __init__(self):
        self.skills = ["Peck","Wind Attack"]
        super().__init__("Birb", "Monster", 10, 12, 100, 50,self.skills,20)
    def action(self):
        select_action = r.choice(self.skills)
        if select_action == self.skills[0]:
            print(f"{self.name} use {self.skills[0]}")
            damage = self.p_Attack()
            print(f"{self.name} do {damage} Damage")
        elif select_action == self.skills[1]:
            print(f"{self.name} use {self.skills[1]}")
            damage = self.m_Attack()
            print(f"{self.name} do {damage} Damage")
