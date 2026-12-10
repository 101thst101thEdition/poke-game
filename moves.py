from models import Move
from effects import *

#Normal
cookItUp = Move('normal',80,100,'Cook It Up','special', selfBuffingEffect, 0, 0, 1, 0, 1, 20, affected='user', extraDescription="Can boost the user's speed and special attack.")
quickAttack = Move('normal',40,100,'Quick Attack', 'physical', None, priority=1, extraDescription="This move goes before other moves")
thrash = Move('normal',100,100,'Thrash', 'physical', selfBuffingEffect, 0, -1, 0, -1, -1, 100, affected='user', extraDescription="Decreases the user's defenses.")
lunge = Move('normal', 60, 100, 'Lunge', 'physical', None)
swift = Move('normal', 60, 100, 'Swift', 'special', None)
pressureCook = Move('normal', 20, 100, 'Pressure Cook', 'special', selfBuffingEffect, 1, 1, 1, 1, 1, 30, affected='user', extraDescription="Can boost the user's stats.")
duelToTheDeath = Move('normal',0,100,'Duel to the Death', 'status', selfBuffingEffect, 2, -2, 2, -2, 0, 100, affected='user', extraDescription="Increases offensive stats and decreases defensive stats.")
#Electric
staticScramble = Move('electric',70,90,'Static Scramble', 'special', staticScrambleEffect, effectChance=50, affected='user', extraDescription="Can randomly increase or decrease user's stats.")
powerSavingMode = Move('electric',0,100,'Power Saving Mode', 'status', selfBuffingEffect, -1, -1, -1, -1, -1, 100, affected='victim', extraDescription="Reduces the target's stats.")
thunderShock = Move('electric',50,100,'Thunder Shock', 'status', None)
fusionBolt = Move('electric', 100, 100, 'Fusion Bolt', 'physical', None)
#Fairy
disarmingVoice = Move('fairy', 40, 100, 'Disarming Voice', 'special', None)
#Dark 
bite = Move('dark', 60, 100, 'Bite', 'physical', None)
