import random

def attack(attacker, defender):
    base_damage = attacker["attack"]
    multiplier = random.uniform(0.5, 1.5)
    damage = int(base_damage * multiplier)
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage, "(random)")
