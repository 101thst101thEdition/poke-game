class Move:
    def __init__(self, mtype, power, accuracy, shownName, category, effect, attackChange = None, defenseChange = None, specialAttackChange = None, specialDefenseChange = None, speedChange = None, effectChance=None, affected=None, priority=0, extraDescription=""):
        self.type = mtype
        self.power = power
        self.accuracy = accuracy
        self.category = category
        self.name = shownName
        self.effect = effect
        self.priority = priority
        self.extraDescription = extraDescription
        self.moveDescription = f"{self.name} - P: {self.power}, Acc: {self.accuracy}%, {self.extraDescription}"
        if self.effect is not None:
            self.attackChange = attackChange
            self.defenseChange = defenseChange
            self.specialAttackChange = specialAttackChange
            self.specialDefenseChange = specialDefenseChange
            self.speedChange = speedChange
            self.effectChance = effectChance
            self.affected = affected
    def __str__(self):
        return f"{self.name} ({self.type}) - P: {self.power}, Acc: {self.accuracy}%"
    def name(self):
        return self.name

class Creature:
    def __init__(self, ctype, maxhp, attack, defense, specialAttack, specialDefense, speed, startingMove, shownName, move2 = None, move3 = None, type2 = None):
        self.type = ctype
        self.type2 = type2
        self.maxhp = maxhp
        self.currenthp = maxhp
        self.attack = attack
        self.defense = defense
        self.specialAttack = specialAttack
        self.specialDefense = specialDefense
        self.speed = speed
        self.moves = [startingMove]
        if move2 is not None:
            self.moves.append(move2)
        if move3 is not None:
            self.moves.append(move3)
        self.name = shownName
        self.tempAttack = 1
        self.tempDefense = 1
        self.tempSpecialAttack = 1
        self.tempSpecialDefense = 1
        self.tempSpeed = 1
        self.attackBuff = 0
        self.defenseBuff = 0
        self.specialAttackBuff = 0
        self.specialDefenseBuff = 0
        self.speedBuff = 0
    def __str__(self):
        if self.type2 is not None:
            return f"{self.name} ({self.type}/{self.type2}) - HP: {self.currenthp}/{self.maxhp}, Attack: {self.attack}, Defense: {self.defense}, Special Attack: {self.specialAttack}, Special Defense: {self.specialDefense}, Speed: {self.speed}, Moves: {[move.name for move in self.moves]}"
        return f"{self.name} ({self.type}) - HP: {self.currenthp}/{self.maxhp}, Attack: {self.attack}, Defense: {self.defense}, Special Attack: {self.specialAttack}, Special Defense: {self.specialDefense}, Speed: {self.speed}, Moves: {[move.name for move in self.moves]}"
    def isAlive(self):
        return self.currenthp > 0
    def resetTempBuffs(self):
        self.tempAttack = self.tempDefense = self.tempSpecialAttack = self.tempSpecialDefense = self.tempSpeed = 1
        self.attackBuff = self.defenseBuff = self.specialAttackBuff = self.specialDefenseBuff = self.speedBuff = 0

class Party:
    def __init__(self, partyLeaderName, p1, p2=None, p3=None, p4=None, p5=None):
        self.party = [p1]
        self.partyLeaderName = partyLeaderName
        if p2 is not None:
            self.party.append(p2)
        if p3 is not None:
            self.party.append(p3)
        if p4 is not None:
            self.party.append(p4)
        if p5 is not None:
            self.party.append(p5)
        self.activeSlot = 0
    def getLiving(self):
        d = []
        for c in self.party:
            if c.isAlive():
                d.append(c)
        return d
    def switch(self, switchTo):
        if switchTo == 'next':
            if self.activeSlot < len(self.party)-1:
                self.party[self.activeSlot].resetTempBuffs()
                if self.party[self.activeSlot+1].isAlive():
                    self.activeSlot = self.activeSlot+1 
            return self.party[self.activeSlot]
        return switchTo
        if switchTo.isAlive() and switchTo != self.party[self.activeSlot] and switchTo in self.party:
            self.party[self.activeSlot].resetTempBuffs()
            self.activeSlot = self.party.index(switchTo)
            return self.party[self.activeSlot]
        else:
            return
    def whoIsActive(self):
        return self.party[self.activeSlot]