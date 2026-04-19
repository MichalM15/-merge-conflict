import random

def attack(attacker, defender):
    damage = attacker["attack"]
    if random.random() < 0.2:
        damage *= 2
        print("CRITICAL HIT!")
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage)
