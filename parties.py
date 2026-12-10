from models import Party
from creatures import *

gymLeaderMausef = buildCreature('Mausef')
gymLeaderPurven = buildCreature('Purven')
gymLeaderParty = Party("Gym Leader", gymLeaderPurven, gymLeaderMausef)

playerParty = Party("Player", voltile)