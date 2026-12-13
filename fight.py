import random
from pathlib import Path

def choose_item(filename):
    path = Path(__file__).with_name(filename)
    with open(path, "r", encoding="utf-8") as file:
        items = file.readlines()
    return random.choice(items).strip()


def calculate_attack(character, weapon):
    return 10 + random.randint(0, len(character)) + len(weapon)


hero = choose_item("heroes.txt")
villain = choose_item("villains.txt")

hero_weapon = choose_item("weapons.txt")
villain_weapon = choose_item("weapons.txt")

hero_power = calculate_attack(hero, hero_weapon)
villain_power = calculate_attack(villain, villain_weapon)

print("Epic Fight!")
print(hero, "vs", villain)

print(hero, "uses", hero_weapon)
print(villain, "uses", villain_weapon)

print(hero, "attack power:", hero_power)
print(villain, "attack power:", villain_power)

if hero_power > villain_power:
    print(hero, "wins!")
elif villain_power > hero_power:
    print(villain, "wins!")
else:
    print("It's a draw!")