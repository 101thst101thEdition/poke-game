from models import Creature
from moves import *

creatureData = {
    #Normal Pokemon
    'Mausef':{
        'type':'normal','hp':75,'attack':70,'defense':65,'specialAttack':50,'specialDefense':60,'speed':60,
        'moves':[cookItUp, thrash, quickAttack], 'type2':'fire'
    },
    'Purven':{
        'type':'normal','hp':70,'attack':40,"defense":85,'specialAttack':50,'specialDefense':60,'speed':40,
        'moves': [thrash, pressureCook, quickAttack]
    },
    'Eevee':{
        'type':'normal','hp':55,'attack':55,'defense':50,'specialAttack':45,'specialDefense':65,'speed':55,
        'moves':[quickAttack, swift, disarmingVoice]},
    #Electric Pokemon
    'Voltile':{
        'type':'electric','hp':65,'attack':75,'defense':40,'specialAttack':80,'specialDefense':60,'speed':70,
        'moves':[staticScramble, thunderShock, quickAttack]
    },
    'Zekrom':{
        'type':'electric','hp':100,'attack':150,'defense':90,'specialAttack':120,'specialDefense':100,'speed':95,
        'moves':[staticScramble, thunderShock, quickAttack], 'type2':'dragon'
    },
    #Fire Pokemon
    'Ho-oh':{
        'type':'fire','hp':106,'attack':130,'defense':90,'specialAttack':110,'specialDefense':154,'speed':90,
        'moves':[pressureCook, quickAttack, bite], 'type2':'flying'
    }
}

def buildCreature(name, moves=None):
    data = creatureData[name]
    moveNames = moves if moves is not None else data['moves']
    moveObjects = [m for m in moveNames]
    return Creature(data['type'], data['hp'], data['attack'], data['defense'], data['specialAttack'], data['specialDefense'], data['speed']
                    , moveObjects[0], name, *moveObjects[1:3], *data['type2'])

#Normal Pokemon
mausef = buildCreature('Mausef')
purven = buildCreature('Purven')
eevee = buildCreature('Eevee')
#Electric Pokemon
voltile = buildCreature('Voltile')
zekrom = buildCreature('Zekrom')
ho_oh = buildCreature('Ho-oh')