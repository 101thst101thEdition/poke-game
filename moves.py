from models import Move
from effects import *

#Normal
cookItUp = Move('normal',80,100,'Cook It Up','special', selfBuffingEffect, 1, 1, 1, 20, affected='user')
quickAttack = Move('normal',40,100,'Quick Attack', 'physical', None, priority=1)
thrash = Move('normal',100,100,'Thrash', 'physical', selfBuffingEffect, 0, -1, -1, 100, affected='user')
lunge = Move('normal', 60, 100, 'Lunge', 'physical', None)
pressureCook = Move('normal', 20, 100, 'Pressure Cook', 'special', selfBuffingEffect, 1, 1, 1, 60, affected='user')
duelToTheDeath = Move('normal',0,100,'Duel to the Death', 'status', selfBuffingEffect, 2, -2, 0, 100, affected='user')
#Electric
staticScramble = Move('electric',70,90,'Static Scramble', 'special', staticScrambleEffect, effectChance=30, affected='user')
powerSavingMode = Move('electric',0,100,'Power Saving Mode', 'status', selfBuffingEffect, -1, -1, -1, 100, affected='victim')
thunderShock = Move('electric',50,100,'Thunder Shock', 'special', None)
