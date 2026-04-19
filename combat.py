import random

def attack(attacker, defender):
    base_damage = attacker["attack"]
    
    # Random Damage
    multiplier = random.uniform(0.5, 1.5)
    damage = int(base_damage * multiplier)
    
    # Critical Hit
    if random.random() < 0.2:
        damage *= 2
        print("CRITICAL HIT!")
        
    # Armor System
    armor = defender.get("armor", 0)
    damage = max(0, damage - armor)
    
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage)
