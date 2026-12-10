from models import Party
from creatures import *

gymLeaderEevee = buildCreature('Eevee')
gymLeaderMausef = buildCreature('Mausef')
gymLeaderPurven = buildCreature('Purven')
gymLeaderParty = Party("Gym Leader",gymLeaderEevee,gymLeaderPurven, gymLeaderMausef)

playerParty = Party("Player", zekrom, ho_oh, eevee)