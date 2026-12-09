
import argparse
import random
import json

from building_data import hints_db
from player import Player
from motivation import motivation, performance_rating
from motivation import motivation, performance_rating
from Check_Answer import AnswerChecker

players = {}

LEADERBOARD_FILE = "leaderboard.json"


def parse_args():
    """
    Mary Magalski
    Techniques: the ArgumentParser class from the argparse module

    Reads the command line arguments. The only command is "start",
    which begins the game.

    Side effects:
        Reads sys.argv. If the command is missing or not "start",
        argparse prints a usage message and exits the program.

    Returns:
        argparse.Namespace: The parsed arguments.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["start"])
    return parser.parse_args()


def load_leaderboard():
    """
    Loads previously saved leaderboard information.

    Returns:
        dict: Player names and their best scores.

    Side effects:
        Reads leaderboard information from leaderboard.json.
    """

    try:
        file = open(LEADERBOARD_FILE, "r")
        leaderboard = json.load(file)
        file.close()
        return leaderboard

    except FileNotFoundError:
        return {}


def save_leaderboard():
    """
    Saves the current leaderboard information to a JSON file.

    Side effects:
        Creates or updates leaderboard.json with player names
        and their best scores.
    """

    file = open(LEADERBOARD_FILE, "w")
    json.dump(players, file, indent=4)
    file.close()


def display_leaderboard():
    """
    Displays the five highest-scoring players on the leaderboard.

    Side effects:
        Prints the player rankings and scores to the console.
    """

    print("\nLeaderboard - Top 5:")

    if not players:
        print("No scores yet!")
        return

    sorted_players = sorted(
        players.items(),
        key=lambda player: player[1],
        reverse=True
    )

    for rank, (name, score) in enumerate(sorted_players[:5], start=1):
        print(f"{rank}. {name} - {score}")


def play_round(player, building_data, checker):
    """
    Mary Magalski

    Allows one player to complete a round of the building guessing game.

    Args:
        player (Player): The player currently taking their turn.
        building_data (dict): A dictionary containing building names
                              and their associated clues.
        checker (AnswerChecker): An object used to check answers
                                 and calculate player scores.

    Side effects:
        Displays clues and prompts the player for answers.
        Updates the player's total and best scores when correct.
        Displays motivation and performance ratings.
        Updates and saves the leaderboard after the round.
    """

    building = random.choice(list(building_data.keys()))
    selections = list(building_data.keys())

    winner_of_round = None
    hints_used = 0

    print(f"\n{player.name}'s turn!")

    for clue in building_data[building]:
        hints_used += 1

        print(f"\nHere is clue number {hints_used}:")
        print(clue)

        answer = input(
            f"{player.name}, what building am I describing? "
        )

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

            rating = performance_rating(is_correct, hints_used)
            print(f"Performance Rating: {rating}")

            break

        elif hints_used < 5:
            print(motivation(False, hints_used))

    if not winner_of_round:
        print(f"\nOut of clues! The building was {building}.")

        print(motivation(False, hints_used))

        rating = performance_rating(False, hints_used)
        print(f"Performance Rating: {rating}")

    # Update the player's best score on the leaderboard.
    Player.update_player(players, player.name, player.best_score)

    # Save the leaderboard after every round.
    save_leaderboard()

    print(f"\n{player.name}'s total score: {player.total_score}")

    if winner_of_round:
        print(f"{player.name} earned points this round!")
    else:
        print(f"{player.name} did not earn points this round.")


def main():
    """
    Mary Magalski
    Technique: F strings with expressions

    Starts and manages the building guessing game.

    Loads the saved leaderboard, collects player information,
    and allows players to take turns completing multiple rounds.

    Side effects:
        Reads command-line arguments.
        Loads building clues and leaderboard information.
        Updates player scores and saves leaderboard changes.
        Prints game messages, scores, and the final leaderboard.
    """

    args = parse_args()

    if args.command == "start":

        # Load the previously saved leaderboard.
        players.update(load_leaderboard())

        player_list = Player.ask_for_players()
        checker = AnswerChecker()

        # Restore returning players' previous best scores.
        for player in player_list:
            if player.name in players:
                player.best_score = max(
                    player.best_score,
                    players[player.name]
                )

        names = " and ".join(player.name for player in player_list)

        print(f"\nWelcome, {names}!")
        print("Let's play!")

        building_data = hints_db("building_info.json")

        if not building_data:
            print("No building information was found.")
            return

        # Start with the first player.
        current_player = 0

        while True:

            # Select the player whose turn it is.
            player = player_list[current_player]

            # Allow the player to complete one round.
            play_round(player, building_data, checker)

            # Display the updated leaderboard.
            display_leaderboard()

            # Move to the next player.
            current_player = (current_player + 1) % len(player_list)

            # Ask whether to continue playing.
            play_again = input(
                "\nWould you like to play another round? (yes/no): "
            ).lower().strip()

            if play_again not in ["yes", "y"]:
                break

            print("\nNext round!")

        print("\nThanks for playing!")

        print("\nFinal Scores:")

        for player in player_list:
            print(f"  {player}")

        display_leaderboard()


if __name__ == "__main__":
    main()