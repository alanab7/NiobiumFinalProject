
import argparse
import random

from building_data import hints_db
from player import Player
from motivation import motivation
from Check_Answer import AnswerChecker

players = {}

def parse_args():
    """
    Mary Magalski

    Creates an ArgumentParser to accept the user's command
    from the command line.

    Returns:
        The parsed command-line arguments.
    
    """
    
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["start"])
    return parser.parse_args()

def main():
    """
    Mary Magalski

    Runs the UMD building guessing game.

    Prompts the player for their name, selects a random building,
    displays clues, checks answers, calculates scores, and
    displays the player's final results.

    Uses f-strings with expressions to display player information
    and game results.
    
    """
    
    args = parse_args()

    if args.command == "start":
        name = input("What is your name? ")

        player = Player(name)
        checker = AnswerChecker()

        print(f"\nWelcome, {player.name}!")
        print("Let's play!")

        building_data = hints_db("building_info.json")

        if not building_data:
            print("No building information was found.")
            return

        building = random.choice(list(building_data.keys()))
        selections = list(building_data.keys())

        hints_used = 0
        is_correct = False

        for clue in building_data[building]:
            hints_used += 1

            print(f"\nHere is clue number {hints_used}:")
            print(clue)

            answer = input("What building am I describing? ")

            is_correct, message, total, best = checker.validate_and_score(
                answer,
                selections,
                building,
                hints_used,
                player.total_score,
                player.best_score
            )

            print(message)

            if is_correct:
                winner = Player.update_player(
                    players, player.name, best
                )
                player.total_score = total
                player.best_score = best
                break

        feedback = motivation(is_correct, hints_used)
        print(feedback)

        if not is_correct:
            print(f"\nOut of clues! The building was {building}.")

        print(f"\nYour total score: {player.total_score}")
        print(f"Your best score: {player.best_score}")

        if players:
            print(f"Current winner: {winner[0]}")
            print(f"Winning score: {winner[1]}")


if __name__ == "__main__":
    main()
