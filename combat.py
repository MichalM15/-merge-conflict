def attack(attacker, defender):
    damage = attacker["attack"]
    armor = defender.get("armor", 0)
    damage = max(0, damage - armor)
    defender["hp"] -= damage
    print(attacker["name"], "hits", defender["name"], "for", damage, "(blocked", armor, ")")
