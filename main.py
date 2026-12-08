
import argparse
import random

from building_data import hints_db
from player import Player
from motivation import motivation
from Check_Answer import AnswerChecker


def parse_args():
    """
    Techniques: the ArgumentParser class from the argparse module
    
    Reads the command line arguments. The only command is "start", which
    begins the game.

    Side effects:
        Reads sys.argv. If the command is missing or not "start", argparse
        prints a usage message and exits the program.

    Returns:
        argparse.Namespace: the parsed arguments
    """
    parser = argparse.ArgumentParser()

    parser.add_argument("command", choices=["start"])

    return parser.parse_args()


def main():

    args = parse_args()

    if args.command == "start":

        name = input("What is your name? ")

        player = Player(name)

        print(f"\nWelcome, {player.name}!")
        print("Let's play!")

        building_data = hints_db("building_info.json")

        chosen = random.choice(building_data)
        building = chosen["name"]
        hints = chosen["clues"]
        
        valid_answers = [b["name"] for b in building_data]
        
        hints_used = 0
        checker = AnswerChecker()
        
        for hint in hints:
            
            hints_used += 1

            print("\nHere is your first clue:")
            print(hint)

            answer = input("What building am I describing? ")

            is_correct, message, player.total_score, player.best_score = (
                checker.validate_and_score(answer, valid_answers, building, 
                                           hints_used, player.total_score, 
                                           player.best_score)
            )

            print(message)
            print(motivation(is_correct, hints_used))

            if is_correct:
                print(f"Your score: {player.total_score}")
                break

        else:
            print(f"\nYou lost! The answer was {building}.")



if __name__ == "__main__":
    main()
