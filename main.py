import pygame
import gif_pygame
from battle import *
from parties import *
import math

pygame.init()
screenLength = 800
screenWidth = 600
screen = pygame.display.set_mode((screenLength, screenWidth))
maxBarLength = 96
clock = pygame.time.Clock()
font = pygame.font.Font('assets/fonts/Micro5-Regular.ttf', 36)
selection = 0

zekromImage = pygame.image.load("assets/pokemonSprites/zekrom.png").convert_alpha()
zekromImage = pygame.transform.scale(zekromImage, (200, 200))

zekromGif = gif_pygame.load("assets/pokemonSprites/zekrom.gif")
zekromGif = gif_pygame.transform.scale(zekromGif, (200, 200), new_gif=True)

databox = pygame.image.load("assets/databox.png").convert_alpha()
databoxFoe = pygame.image.load("assets/databoxFoe.png").convert_alpha()
fightOverlay = pygame.image.load("assets/fightOverlay.png").convert_alpha()
def drawHpBar(creature, x, y):
    currenthp = creature.currenthp
    maxhp = creature.maxhp
    ratio = currenthp/maxhp
    hpBarLength = round(ratio * maxBarLength)
    if ratio <= 0.2:
        hpColor = (255,0,0)
    elif ratio <= 0.5:
        hpColor = (255,255,0)
    else:
        hpColor = (0,255,0)
    pygame.draw.rect(screen, hpColor, (x, y, hpBarLength, 4))
miscText = "Press SPACE to attack, UP/DOWN to select move"
running = True
databox_font = pygame.font.Font('assets/fonts/Micro5-Regular.ttf', 30)
fight_font = pygame.font.Font('assets/fonts/Micro5-Regular.ttf', 24)
specialCategory = pygame.image.load("assets/specialIcon.png").convert_alpha()
physicalCategory = pygame.image.load("assets/physicalIcon.png").convert_alpha()
statusCategory = pygame.image.load("assets/statusIcon.png").convert_alpha()

typeBackgroundDict = {
    'electric': pygame.image.load("assets/electricBar.png").convert_alpha(),
    'normal': pygame.image.load("assets/normalBar.png").convert_alpha()
}

while running:
    botActive = gymLeaderParty.whoIsActive()
    playerActive = playerParty.whoIsActive()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE and playerActive.isAlive() and botActive.isAlive():
                playRound(playerActive, playerActive.moves[selection], botActive, switchToWho = None, botParty = gymLeaderParty)
            if event.key == pygame.K_UP:
                selection = (selection - 1) % len(playerActive.moves)
            if event.key == pygame.K_DOWN:
                selection = (selection + 1) % len(playerActive.moves)
    screen.fill((30,30,30))
    creature1text = databox_font.render(f"{playerActive.name} {playerActive.currenthp}/{playerActive.maxhp}", True, (0,0,0))
    for move in playerActive.moves:
        moveBackground = pygame.draw.rect(screen, (50,50,50), (0, 150 + playerActive.moves.index(move)*30, 200, 30))
        moveText = databox_font.render(move.name, False, (255,255,255))
        screen.blit(moveText, (5, 155 + playerActive.moves.index(move)*30))
        if playerActive.moves.index(move) == selection:
            pygame.draw.rect(screen, (255,255,255), moveBackground, 2)
    creature2text = databox_font.render(botActive.name, False, (0,0,0))
    zekromGif.render(screen, (500, 100))
    screen.blit(fightOverlay, (0, 500))
    moveBackground = typeBackgroundDict.get(playerActive.moves[selection].type, None)
    if moveBackground:
        moveBackground = pygame.transform.scale(moveBackground, (64, 24))
        screen.blit(moveBackground, (432, 535))
    screen.blit(databox, (548, 300))
    screen.blit(databoxFoe, (0, 0))
    drawHpBar(playerActive, 684, 340)
    drawHpBar(botActive, 118, 40)
    moveCategory = playerActive.moves[selection].category
    if moveCategory == 'special':
        screen.blit(specialCategory, (310, 568))
    elif moveCategory == 'physical':
        screen.blit(physicalCategory, (310, 568))
    elif moveCategory == 'status':
        screen.blit(statusCategory, (310, 568))
    #Text
    screen.blit(creature1text, (574,310))
    screen.blit(creature2text,(10,10))
    screen.blit(databox_font.render(miscText, False, (255,255,255), wraplength=500), (0, 300))
    fightOverlayText = fight_font.render(playerActive.moves[selection].moveDescription, False, (0,0,0), wraplength=325)
    screen.blit(fightOverlayText, (20, 512))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()