import pygame
from battle import *
import battle
from parties import *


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

running = True
while running:
    botActive = gymLeaderParty.whoIsActive()
    playerActive = playerParty.whoIsActive()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE:
                if playerActive.isAlive() and botActive.isAlive():
                    playRound(playerActive, playerActive.moves[selection], botActive, switchToWho = None, botParty = gymLeaderParty)
            if event.key == pygame.K_UP:
                selection = (selection - 1) % len(playerActive.moves)
            if event.key == pygame.K_DOWN:
                selection = (selection + 1) % len(playerActive.moves)
            print(f"Selected move: {playerActive.moves[selection].name}")
    screen.fill((30,30,30))

    drawHpBar(playerActive, 0, 0)
    drawHpBar(botActive, 500, 500)
    creature1text = font.render(f"{playerActive.name}: {playerActive.currenthp}/{playerActive.maxhp}", True, (255,255,255))
    for move in playerActive.moves:
        moveBackground = pygame.draw.rect(screen, (50,50,50), (0, 150 + playerActive.moves.index(move)*30, 200, 30))
        moveText = font.render(move.name, True, (255,255,255))
        screen.blit(moveText, (5, 155 + playerActive.moves.index(move)*30))
        if playerActive.moves.index(move) == selection:
            pygame.draw.rect(screen, (255,255,255), moveBackground, 2)
    screen.blit(font.render(battle.whatBotMoveUsedRecently().name if battle.whatBotMoveUsedRecently() is not None else "No move used", True, (255,255,255)), (630,430))
    creature2text = font.render(f"{botActive.name}: {botActive.currenthp}/{botActive.maxhp}", True, (255,255,255))
    screen.blit(creature1text, (0,100))
    screen.blit(creature2text,(630,470))
    pygame.display.flip()
    clock.tick(60)
    print("hi im kalvin a virus in this game if ur seeing this message then ur computer is infected with kalvin virus and ur computer will be destroyed in 5 seconds")
pygame.quit()