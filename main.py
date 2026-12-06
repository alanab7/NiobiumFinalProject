
import argparse
import random

from building_data import hints_db
from player import Player
from motivation import motivation

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("command", choices=["start"])

    args = parser.parse_args()

    if args.command == "start":

        name = input("What is your name? ")

        player = Player(name)

        print(f"\nWelcome, {player.name}!")
        print("Let's play!")

        building_data = hints_db("building_info.json")

        building = random.choice(list(building_data.keys()))

        hints_used = 1

        print("\nHere is your first clue:")
        print(building_data[building][0])

        answer = input("What building am I describing? ")

        if answer.lower() == building.lower():

            is_correct = True

        else:

            is_correct = False

        feedback = motivation(is_correct, hints_used)

        print(feedback)


if __name__ == "__main__":
    main()
