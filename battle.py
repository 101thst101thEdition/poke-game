from creatures import *
from moves import *
from typechart import *
from parties import *
import random
import math

def damageCalculation(attacker, victim, move, randomizeOverride=None):
    typeMultiplier = 1
    if victim.type in superEffective.get(move.type, []):
        typeMultiplier *= 2
    elif victim.type in notVeryEffective.get(move.type, []):
        typeMultiplier *= 0.5
    elif victim.type in immune.get(move.type, []):
        typeMultiplier *= 0
    if victim.type2 is not None:
        if victim.type2 in superEffective.get(move.type, []):
            typeMultiplier *= 2
        elif victim.type2 in notVeryEffective.get(move.type, []):
            typeMultiplier *= 0.5
        elif victim.type2 in immune.get(move.type, []):
                typeMultiplier *= 0
    randomFactor = random.uniform(0.85,1) if randomizeOverride is None else randomizeOverride
    if move.type == attacker.type or move.type == attacker.type2:
                stab = 1.5
    else: stab = 1
    if move.category == 'physical':
        base   = (move.power * (attacker.attack*attacker.tempAttack) / (victim.defense*victim.tempDefense)) / 5 + 2
    elif move.category == 'special':
        base   = (move.power * (attacker.specialAttack*attacker.tempSpecialAttack) / (victim.specialDefense*victim.tempSpecialDefense)) / 5 + 2
    damage = base * typeMultiplier * randomFactor * stab
    return damage, typeMultiplier

def attack(attacker, victim, move):
    if move.category != 'status':
        damage, typeMultiplier = damageCalculation(attacker, victim, move)
        if typeMultiplier == 0:
            print(f"{attacker.name} used {move.name}!")
            print("It has no effect...")
            return
        if random.randint(1,100) <= move.accuracy:
            if random.randint(1,12) == 1:
                damage *= 1.5
                print("The attack seems to be strong...")
            damage = math.ceil(damage)
            if damage < 1:
                damage = 1
            if damage > victim.currenthp:
                damage = victim.currenthp
            victim.currenthp -= damage
            print(f"Damage: {damage}")
            if typeMultiplier == 4:
                print("It's critically effective!")
            elif typeMultiplier == 2:
                print("It's super effective!")
            elif typeMultiplier == 0.5:
                print("It's not very effective...")
            elif typeMultiplier == 0.25:
                print("It's very ineffective...")
            print(f"{victim.name}'s HP: {victim.currenthp}/{victim.maxhp}")
            if move.effect is not None:
                if random.randint(1, 100) <= move.effectChance:
                    move.effect(attacker if move.affected == 'user' else victim, move.attackChange, move.defenseChange, move.specialAttackChange, move.specialDefenseChange, move.speedChange, damage)
        else: print('Miss!')
    else:
        if random.randint(1,100) <= move.accuracy:
            if move.effect is not None:
                if random.randint(1, 100) <= move.effectChance:
                    move.effect(attacker if move.affected == 'user' else victim, move.attackChange, move.defenseChange, move.specialAttackChange, move.specialDefenseChange, move.speedChange, 0)

botRecentlyUsedMove = None
def playRound(creature1, move1, creature2, switchToWho = None, botParty = None):
    global botRecentlyUsedMove
    tempMove = botChooseMove(creature2, creature1)
    if switchToWho is not None and switchToWho.isAlive():
        playerParty.switch(switchToWho)
        first = creature2
        second = switchToWho
        move = tempMove
        attack(first, second, move)
        return
    elif switchToWho is not None and not switchToWho.isAlive():
        print(f"{switchToWho.name} has fainted! You cannot switch to it.")
        return
    if move1.priority > tempMove.priority:
        first = creature1
        second = creature2
        move = move1
        move2 = tempMove
    elif move1.priority < tempMove.priority:
        first = creature2
        second = creature1
        move = tempMove
        move2 = move1
    elif move1.priority == tempMove.priority:
        if creature1.speed * creature1.tempSpeed > creature2.speed * creature2.tempSpeed:
            first = creature1
            second = creature2
            move = move1
            move2 = tempMove
        elif creature1.speed * creature1.tempSpeed < creature2.speed * creature2.tempSpeed:
            first = creature2
            second = creature1
            move = tempMove
            move2 = move1
        else:
            if random.randint(0,1) == 0:
                first = creature1
                second = creature2
                move = move1
                move2 = tempMove
            else:
                first = creature2
                second = creature1
                move = tempMove
                move2 = move1
    attack(first, second, move)
    print(f'Bot move: {tempMove.name}')
    botRecentlyUsedMove = tempMove
    if second.isAlive():
        attack(second, first, move2)
        if not first.isAlive():
            print(f"{first.name} has fainted!")
            if first == creature1:
                playerParty.switch('next')
            elif first == creature2:
                botParty.switch('next')
    elif not second.isAlive():
        print(f"{second.name} has fainted!")
        if second == creature1:
            playerParty.switch('next')
        elif second == creature2:
            botParty.switch('next')

def botChooseMove(user, target):
    bestMove = user.moves[0]
    bestDamage = 0
    for move in user.moves:
        damage, typeMultiplier = damageCalculation(user, target, move, randomizeOverride=1)
        statusEffectScore = 0
        if move.effect not in(None, staticScrambleEffect, healEffect):
            attackChange = move.attackChange if move.attackChange is not None else 0
            defenseChange = move.defenseChange if move.defenseChange is not None else 0
            specialAttackChange = move.specialAttackChange if move.specialAttackChange is not None else 0
            specialDefenseChange = move.specialDefenseChange if move.specialDefenseChange is not None else 0
            speedChange = move.speedChange if move.speedChange is not None else 0
            if move.affected == 'user':
                statusEffectScore = (attackChange + defenseChange + specialAttackChange + specialDefenseChange + speedChange) * 15 * move.effectChance/100
            elif move.affected == 'victim':
                statusEffectScore = abs(attackChange + defenseChange + specialAttackChange + specialDefenseChange + speedChange) * 12 * move.effectChance/100
        elif move.effect is staticScrambleEffect:
            statusEffectScore = 10
        elif move.effect is healEffect:
            healAmount = round(damage * 0.75)
            c = min(user.currenthp + healAmount, user.maxhp)
            statusEffectScore = (c - user.currenthp) * 1.5
        if target.attackBuff < 0:
            statusEffectScore *=0.75
        if target.defenseBuff < 0:
            statusEffectScore *=0.75
        if target.speed * target.tempSpeed > user.speed * user.tempSpeed and move.priority > 0:
            statusEffectScore += 2 / (user.currenthp/user.maxhp)
        if damage >= target.currenthp:
            statusEffectScore += 60
            damage = target.currenthp
        damage += statusEffectScore
        damage *= random.uniform(0.75,1)
        if damage > bestDamage:
            bestDamage = damage
            bestMove = move
    return bestMove
def whatBotMoveUsedRecently():
    global botRecentlyUsedMove
    return botRecentlyUsedMove