from models import Creature
from moves import *

creatureData = {
    #Fire Creatures
    'Flamup':{
        'type':'fire','hp':70,'attack':70,'defense':45,'speed':65,
        'moves': [flameFury, quickAttack, fireDance]
    },
    #Water Creatures
    'Tidalotl':{
        'type':'water','hp':85,'attack':50,'defense':70,'speed':45,
        'moves': [pressureWash, aquaRing, waterJet]
    },
    #Grass Creatures
    'Mossbeetle':{
        'type':'grass','hp':75,'attack':60,'defense':65,'speed':50,
        'moves': [mossyMash, leechLife, overgrowth]
    },
    #Normal Creatures
    'Mausef':{
        'type':'normal','hp':75,'attack':70,'defense':65,'speed':60,
        'moves':[cookItUp, thrash, quickAttack]
    },
    'Rostirre':{
        'type':'normal','hp':50,'attack':65,"defense":50,'speed':75,
        'moves': [lunge, pressureCook, quickAttack]
    },
    'Purven':{
        'type':'normal','hp':70,'attack':40,"defense":85,'speed':40,
        'moves': [thrash, pressureCook, quickAttack]
    },
    #Electric Creatures
    'Voltile':{
        'type':'electric','hp':65,'attack':75,'defense':40,'speed':70,
        'moves':[staticScramble, thunderShock, powerSavingMode]
    },
    'Boltolt':{
        'type':'electric','hp':40,'attack':80,'defense':30,'speed':80,
        'moves':[fissionBolt, thunderShock, powerSavingMode]
    
    },
    #Rock Creatures
    'Rockjaw':{
        'type':'rock','hp':90,'attack':45,'defense':80,'speed':20,
        'moves':[rockThrow, rockSlide, rockOn]
    },
    #Flying Creature
    'Dartlix':{
        'type':'flying','hp':70,'attack':65,'defense':50,'speed':80,
        'moves':[staticScramble, thunderShock, powerSavingMode]
    }
}

def buildCreature(name, moves=None):
    data = creatureData[name]
    moveNames = moves if moves is not None else data['moves']
    moveObjects = [allMoves[m] for m in moveNames]
    return Creature(data['type'], data['hp'], data['attack'], data['defense'],
                    data['speed'], moveObjects[0], name, *moveObjects[1:3])

#Fire Creatures
flamup = buildCreature('Flamup')
#Water Creatures
tidalotl = buildCreature("Tidalotl")
#Grass Creatures
mossbeetle = buildCreature('Mossbeetle')
#Normal Creatures
mausef = buildCreature('Mausef')
rostirre = buildCreature('Rostirre')
purven = buildCreature('Purven')
#Electric Creatures
voltile = buildCreature('Voltile')
boltolt = buildCreature('Boltolt')
#Rock Creatures
rockjaw = buildCreature('Rockjaw')
#Flying Creatures
dartlix = buildCreature('Dartlix')