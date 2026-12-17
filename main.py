from file_utils import get_random_from_file
from pathlib import Path

from character import Hero, Villain


heroes_file = Path(__file__).resolve().parent / "heroes.txt"
villains_file = Path(__file__).resolve().parent / "villains.txt"
weapons_file = Path(__file__).resolve().parent / "weapons.txt"

hero_name = get_random_from_file(heroes_file)
hero_weapon = get_random_from_file(weapons_file)
villain_name = get_random_from_file(villains_file)
villain_weapon = get_random_from_file(weapons_file)

hero = Hero(hero_name, hero_weapon)
villain = Villain(villain_name, villain_weapon)

print("=== BATTLE Begins ===")

print(f"Hero: {hero.name} | HP: {hero.hp} | Weapon: {hero_weapon}")
print(f"Villain: {villain.name} | HP: {villain.hp} | Weapon: {villain.weapon}")

round_number = 1

while hero.is_alive() and villain.is_alive():
    print(f"--- Round {round_number} ---")

    hero.attack(villain)

    if not villain.is_alive():
        break

    villain.attack(hero)

    round_number = round_number + 1

print("=== BATTLE ENDS ===")

if hero.is_alive():
    print("Hero saves the day!")
else:
    print("The Dark Side Wins!")