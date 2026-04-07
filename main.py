my_stats = {'HP' : 80, 'MP' : 40, 'Gold' : 120}
def get_stats(stats, key):
    try:
        return stats[key]
    except KeyError:
        print('Stat Not Found')
    except TypeError:
        print('Key Must Be A String')
print(get_stats(my_stats, 'HP'))
print(get_stats(my_stats, 'HPX'))
print(get_stats(my_stats, '5'))


def heal_hero(hero_hp, heal_amount):
    try:
        heal_amount = int(heal_amount)
        new_hp = hero_hp + (heal_amount)
    except ValueError:
        print('Invalid Heal Amount')
    else:
        print(f"Healed! HP: {new_hp}")
    finally:
        print("Healing Attempt Over")

heal_hero(25, 'Max')
heal_hero(20, '25')


weapons = ["dagger", "sword", "staff", "bow"]
weapons_lengths = [len(w) for w in weapons]
print(weapons_lengths)

damage = [15, 22, 8, 30, 11]
double_damage = [2 * d for d in damage]
print(double_damage)

party = [
    {"name": "Aria",  "level": 15},
    {"name": "Brom",  "level": 7},
    {"name": "Caela", "level": 22},
    {"name": "Dex",   "level": 3},]
odd_levels = [h['name'] for h in party if h['level'] % 2 != 1]
print(odd_levels)
