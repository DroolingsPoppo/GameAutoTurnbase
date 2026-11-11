class Player:
    def __init__(self):
        self.hp = 500
        self.atk = 100
        self.matk = 80
        self.pdef = 50
        self.mdef = 20
        self.mp = 200
        self.spd = 10
    def p_Attack(self):
        damage = 1.2 * self.atk
        return (damage)  
    def skill_Attack(self, n):
        setskills = self.skills
        multiply = n
        damage = multiply * self.matk
        return (damage)
#ต้องแก้เพิ่มเติมเช่น การกำหนดค่าสเตตัสแบบสุ่มหรือกำหนดเอง