#Name: Jacob Alexander
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.
heroHP = partyDict["Shadowheart"]["HP"]
heroAC = partyDict["Shadowheart"]["AC"]
heroAtkMod = partyDict["Shadowheart"]["AtkMod"]
heroDamage = partyDict["Shadowheart"]["Damage"]
heroHit = 0
heroCritHit = 0
heroInit = partyDict["Shadowheart"]["Init"]
heroDamageOutput = 0
trollHP = enemyDict["Troll"]["HP"]
trollAC = enemyDict["Troll"]["AC"]
trollAtkMod = enemyDict["Troll"]["AtkMod"]
trollDamage = enemyDict["Troll"]["Damage"]
trollHit = 0
trollCritHit = 0
trollInit = enemyDict["Troll"]["Init"]
trollDamageOutput = 0
whosturn : 0
print(heroHP, trollHP)
print("ShadowHeart is going to fight a Troll, rolling for init . . .")
time.sleep(5)
if heroDamage + heroInit >= trollDamage + trollInit:
    print("Shadowheart is going first")
    whosturn = 1
    time.sleep(5)
else:
    print("Troll is going first")
    whosturn = 2
    time.sleep(5)

while not  heroHP <= 0 and not trollHP <= 0:
    print("Round stats :")
    print(f"Shadowheart is at {heroHP} HP")
    print(f"troll is at {trollHP} HP")

    if whosturn == 1:
        print("Shadowheart is rolling . . .")
        time.sleep(5)
        rollD20 = random.randint(1,20)
        print(rollD20)
        if rollD20 == 1:
            time.sleep(5)
            print("Critical miss")
            whosturn = 2
            continue
        elif rollD20 == 20:
            time.sleep(5)
            ("Critical hit")
            heroHit = 1
            heroCritHit = 1
            continue
        else:
            if rollD20 + heroAtkMod >= trollAC:
                heroHit = 1
            else:
                heroHit = 0

        if heroHit == 1:
            if heroCritHit == 1:
                heroDamageOutput = heroDamage * 2
            else:
                heroDamageOutput = heroDamage
        trollHP = trollHP - heroDamageOutput
        time.sleep(5)
        if not whosturn == 2:
            print(f"Shadowheart did {heroDamage} damage to troll, Troll is now at {trollHP} HP")
            whosturn = 2
            time.sleep(5)
            print("Troll's turn")
        else:
            print(f"Shadowheart missed, Troll is now at {trollHP} HP")
            time.sleep(1)
        time.sleep(5)
    if whosturn == 2:
        print("Troll is rolling . . .")
        time.sleep(5)
        rollD20 = random.randint(1,20)
        print(rollD20)
        if rollD20 == 1:
            time.sleep(5)
            print("Critical miss")
            whosturn = 1
            continue
        elif rollD20 == 20:
            time.sleep(5)
            ("Critical hit")
            trollHit = 1
            trollCritHit = 1
            continue
        else:
            if rollD20 + trollAtkMod >= heroAC:
                trollHit = 1
            else:
                trollHit = 0

        if trollHit == 1:
            if trollCritHit == 1:
                trollDamageOutput = trollDamage * 2
            else:
                trollDamageOutput = trollDamage
        heroHP = heroHP - trollDamageOutput
        if not whosturn == 1:
            time.sleep(5)
            print(f"Troll did {trollDamage} damage to Shadowheart, Shadowheart is now at {heroHP} HP")
            whosturn = 1
            time.sleep(5)
        else:
            time.sleep(5)
            print(f"Troll missed, Shadowheart is now at {heroHP} HP")
            time.sleep(5)

else:
    if trollHP <= 0:
        time.sleep(3)
        print("Shadowheart won the fight!")
    else:
        time.sleep(3)
        print("Troll won the fight!")