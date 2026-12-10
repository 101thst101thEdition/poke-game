import pygame
from battle import *
from parties import *
import math

pygame.init()
screenLength = 800
screenWidth = 600
screen = pygame.display.set_mode((screenLength, screenWidth))
maxBarLength = 96
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
selection = 0

zekromImage = pygame.image.load("spritePack/pokemonSprites/zekrom.png").convert_alpha()
zekromImage = pygame.transform.scale(zekromImage, (200, 200))

databox = pygame.image.load("spritePack/databox.png").convert_alpha()
databoxFoe = pygame.image.load("spritePack/databoxFoe.png").convert_alpha()
fightOverlay = pygame.image.load("spritePack/fightOverlay.png").convert_alpha()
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
databox_font = pygame.font.Font(None, 30)
fight_font = pygame.font.Font(None, 24)


typeBackgroundDict = {
    'electric': pygame.image.load("spritePack/electricBar.png").convert_alpha(),
    'normal': pygame.image.load("spritePack/normalBar.png").convert_alpha()
}

while running:
    botActive = gymLeaderParty.whoIsActive()
    playerActive = playerParty.whoIsActive()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE:
                playRound(playerActive, playerActive.moves[selection], botActive, switchToWho = None, botParty = gymLeaderParty)
            if event.key == pygame.K_UP:
                selection = (selection - 1) % len(playerActive.moves)
            if event.key == pygame.K_DOWN:
                selection = (selection + 1) % len(playerActive.moves)
    screen.fill((30,30,30))
    creature1text = databox_font.render(f"{playerActive.name} {playerActive.currenthp}/{playerActive.maxhp}", True, (0,0,0))
    for move in playerActive.moves:
        moveBackground = pygame.draw.rect(screen, (50,50,50), (0, 150 + playerActive.moves.index(move)*30, 200, 30))
        moveText = databox_font.render(move.name, True, (255,255,255))
        screen.blit(moveText, (5, 155 + playerActive.moves.index(move)*30))
        if playerActive.moves.index(move) == selection:
            pygame.draw.rect(screen, (255,255,255), moveBackground, 2)
    creature2text = databox_font.render(botActive.name, True, (0,0,0))
    screen.blit(zekromImage, (500, 0))
    screen.blit(fightOverlay, (0, 500))
    moveBackground = typeBackgroundDict.get(playerActive.moves[selection].type, None)
    if moveBackground:
        moveBackground = pygame.transform.scale(moveBackground, (64, 24))
        screen.blit(moveBackground, (432, 535))
    screen.blit(databox, (548, 300))
    screen.blit(databoxFoe, (0, 0))
    drawHpBar(playerActive, 684, 340)
    drawHpBar(botActive, 118, 40)
    #Text
    screen.blit(creature1text, (574,310))
    screen.blit(creature2text,(10,10))
    screen.blit(databox_font.render(miscText, True, (255,255,255), wraplength=500), (0, 300))
    fightOverlayText = fight_font.render(playerActive.moves[selection].moveDescription, True, (0,0,0), wraplength=325)
    screen.blit(fightOverlayText, (20, 520))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()