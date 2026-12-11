
import json

LEADERBOARD_FILE = "leaderboard.json"


def leaderboard(players):
    """
    Ranks all players by their best scores.
    Players with tied scores receive the same rank.

    Args:
        players (dict): Player names and their best scores.

    Returns:
        list: Rankings, player names, and scores.
    """

    ranked = sorted(players.items(), key=lambda pair: pair[1], reverse=True)

    results = []
    rank = 0
    position = 0
    previous_score = None

    for name, score in ranked:
        position += 1

        if score != previous_score:
            rank = position
            previous_score = score

        results.append((rank, name, score))

    return results


def load_leaderboard():
    """
    Loads previously saved leaderboard information.

    Returns:
        dict: Player names and their best scores.
    """

    try:
        file = open(LEADERBOARD_FILE, "r")
        players = json.load(file)
        file.close()
        return players

    except FileNotFoundError:
        return {}


def save_leaderboard(players):
    """
    Saves the current leaderboard information to a JSON file.

    Args:
        players (dict): Player names and their best scores.
    """

    file = open(LEADERBOARD_FILE, "w")
    json.dump(players, file, indent=4)
    file.close()


def display_leaderboard(players):
    """
    Displays the five highest-scoring players.

    Args:
        players (dict): Player names and their best scores.
    """

    print("\nLeaderboard - Top 5:")

    if not players:
        print("No scores yet!")
        return

    ranked_players = leaderboard(players)

    for rank, name, score in ranked_players[:5]:
        print(f"{rank}. {name} - {score}")
