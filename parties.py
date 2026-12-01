from models import Party
from creatures import *

gymLeaderMausef = buildCreature('Mausef')
gymLeaderRostirre = buildCreature('Rostirre')
gymLeaderPurven = buildCreature('Purven')
gymLeaderParty = Party(gymLeaderRostirre,gymLeaderPurven,gymLeaderMausef)

playerParty = Party(flamup,mossbeetle,tidalotl)