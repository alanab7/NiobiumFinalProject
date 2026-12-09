import argparse
import random

from building_data import hints_db
from player import Player
from motivation import motivation, performance_rating
from Check_Answer import AnswerChecker

players = {}

def parse_args():
    """
    Mary Magalski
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
    """
    Mary Magalski
    F strings with expressions
    """
    
    args = parse_args()

    if args.command == "start":

        player_list = Player.ask_for_players()
        checker = AnswerChecker()

        names = " and ".join(player.name for player in player_list)
        print(f"\nWelcome, {names}!")
        print("Let's play!")

        building_data = hints_db("building_info.json")

        if not building_data:
            print("No building information was found.")
            return

        building = random.choice(list(building_data.keys()))
        selections = list(building_data.keys())

        winner_of_round = None
        hints_used = 0

        for clue in building_data[building]:
            hints_used += 1

            print(f"\nHere is clue number {hints_used}:")
            print(clue)

            for player in player_list:
                answer = input(f"{player.name}, what building am I describing? ")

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
                    player.total_score = total
                    player.best_score = best
                    winner_of_round = player
                    print(motivation(is_correct, hints_used))
                    rating = performance_rating (is_correct, hints_used)
                    print(f"Performance Rating: {rating}")
                    break
                elif hints_used < 5:
                    print(motivation(False, hints_used))

            if winner_of_round:
                break

        if not winner_of_round:
            print(f"\nOut of clues! The building was {building}.")
            print(motivation(False, hints_used))
            rating = performance_rating(False, hints_used)
            print(f"Performance Rating: {rating}")

        for player in player_list:
            Player.update_player(players, player.name, player.best_score)

        print("\nScores:")
        for player in player_list:
            print(f"  {player}")

        if winner_of_round:
            if len(player_list) == 1:
                print(f"\nYou got it with {winner_of_round.total_score} points!")
            else:
                print(f"\n{winner_of_round.name} wins with {winner_of_round.total_score} points!")
        else:
            print("\nNobody guessed it, so nobody scores this round.")

        print("\nLeaderboard:")
        for rank, name, score in Player.leaderboard(players):
            print(f"{rank}. {name} - {score}")


if __name__ == "__main__":
    main()