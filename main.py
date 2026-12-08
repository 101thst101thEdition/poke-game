import pygame
from battle import *
import battle
from parties import *
import math


pygame.init()
screenLength = 800
screenWidth = 600
screen = pygame.display.set_mode((screenLength, screenWidth))
maxBarLength = 300
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
selection = 0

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
        
    pygame.draw.rect(screen, (0,0,0), (x, y, maxBarLength, 100))
    pygame.draw.rect(screen, hpColor, (x, y, hpBarLength, 100))
miscText = "Press SPACE to attack, UP/DOWN to select move"
botMiscText = "The bot is ready to attack, but is waiting for you to select a move"
running = True
botThinking = False
initialTick = None
while running:
    botActive = gymLeaderParty.whoIsActive()
    playerActive = playerParty.whoIsActive()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE and not botThinking:
                if playerActive.isAlive() and botActive.isAlive():
                    botThinking = True
                    initialTick = pygame.time.get_ticks()
            if event.key == pygame.K_UP and not botThinking:
                selection = (selection - 1) % len(playerActive.moves)
            if event.key == pygame.K_DOWN and not botThinking:
                selection = (selection + 1) % len(playerActive.moves)
            print(f"Selected move: {playerActive.moves[selection].name}")
    screen.fill((30,30,30))
    if botThinking and pygame.time.get_ticks() - initialTick >= 2000:
        botThinking = False
        playRound(playerActive, playerActive.moves[selection], botActive, switchToWho = None, botParty = gymLeaderParty)
        botMiscText = f"{gymLeaderParty.partyLeaderName} uses {battle.whatBotMoveUsedRecently().name}"
    elif botThinking:
        d = (pygame.time.get_ticks() - initialTick) // 500 % 4
        botMiscText = f"The bot is thinking" + "." * d

    drawHpBar(playerActive, 0, 0)
    drawHpBar(botActive, 500, 500)
    creature1text = font.render(f"{playerActive.name}: {playerActive.currenthp}/{playerActive.maxhp}", True, (255,255,255))
    for move in playerActive.moves:
        moveBackground = pygame.draw.rect(screen, (50,50,50), (0, 150 + playerActive.moves.index(move)*30, 200, 30))
        moveText = font.render(move.name, True, (255,255,255))
        screen.blit(moveText, (5, 155 + playerActive.moves.index(move)*30))
        if playerActive.moves.index(move) == selection:
            pygame.draw.rect(screen, (255,255,255), moveBackground, 2)
    creature2text = font.render(f"{botActive.name}: {botActive.currenthp}/{botActive.maxhp}", True, (255,255,255))
    screen.blit(creature1text, (0,100))
    screen.blit(creature2text,(630,470))
    screen.blit(font.render(botMiscText, True, (255,255,255), wraplength=500), (0, 500))
    screen.blit(font.render(miscText, True, (255,255,255), wraplength=500), (0, 300))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()