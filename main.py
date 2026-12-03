import argparse
import random

from building_data import hints_db
from player import Player


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("command", choices=["start"])

    args = parser.parse_args()

    if args.command == "start":

        name = input("What is your name? ")
        
        player = Player(name)

        print(f"\nWelcome, {player.name}!")
        print("Let's play!")

        building_data = hints_db("building_info.txt")

        building = random.choice(list(building_data.keys()))

        print("\nHere is your first clue:")
        print(building_data[building][0])


if __name__ == "__main__":
    main()