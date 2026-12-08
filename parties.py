from models import Party
from creatures import *

gymLeaderMausef = buildCreature('Mausef')
gymLeaderRostirre = buildCreature('Rostirre')
gymLeaderPurven = buildCreature('Purven')
gymLeaderParty = Party("Gym Leader", gymLeaderRostirre, gymLeaderPurven, gymLeaderMausef)

playerParty = Party("Player", flamup, mossbeetle, tidalotl)