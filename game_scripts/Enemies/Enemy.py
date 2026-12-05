from game_scripts.Character import Character
class Enemy(Character):
    def __init__(self, name, cha_class, atk_pt, matk_pt, hp, mp, skills, spd):
        super().__init__(name, cha_class, atk_pt, matk_pt, hp, mp, skills, spd)
    def p_Attack(self):
        damage = 1.2 * self.atk_pt // 1
        return damage
    def m_Attack(self):
        damage = 1.2 * self.matk_pt // 1 
        return damage
    def take_damage(self,damage):
        self.hp = self.hp - damage
    def die(self):
        if self.hp <= 0:
            return print(f"{self.name} is dead.")