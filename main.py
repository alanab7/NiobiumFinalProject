
import argparse
import random

from building_data import hints_db
from player import Player
from motivation import motivation
from Check_Answer import validate_and_score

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

        # Select a random building
        building = random.choice(list(building_data.keys()))

        # Create answer selections
        selections = list(building_data.keys())

        hints_used = 1
        is_correct = False

        # Continue giving clues until the player guesses correctly
        # or runs out of clues
        while hints_used <= 5 and not is_correct:

            print(f"\nHere is clue {hints_used}:")
            print(building_data[building][hints_used - 1])

            answer = input("What building am I describing? ")

            is_correct, message, player.total_score, player.best_score = validate_and_score(
                answer,
                selections,
                building,
                hints_used,
                player.total_score,
                player.best_score
            )

            print(message)

            if is_correct:
                feedback = motivation(is_correct, hints_used)
                print(feedback)

            else:
                hints_used += 1

        if not is_correct:
            print(f"\nOut of clues! The building was {building}.")

        print(f"\nYour total score: {player.total_score}")
        print(f"Your best score: {player.best_score}")


if __name__ == "__main__":
    main()
