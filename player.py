import re


class Player:
    """Represent a player and their best score."""

    def __init__(self, name):
        """Create a new player."""
        self.name = name
        self.total_score = 0
        self.best_score = 0

    def update_player(players, name, best_score):
        """Record a player's best score and return the current winner.

        Adds the player if they're new, or raises their stored best score when
        the new score is higher, then reports who is currently in the lead.

        Args:
            players (dict): maps each player's name (str) 
                to their best score (int).
            name (str): the player's name.
            best_score (int): the player's best score (as computed elsewhere).

        Returns:
            tuple[str, int]: the current winner's (name, best_score).

        Side effects:
            Adds the player or updates their stored best score when the new
            score is greater.
        """
        if name in players:
            if best_score > players[name]:
                players[name] = best_score
        else:
            players[name] = best_score
        winner = max(players, key=lambda n: players[n])
        return (winner, players[winner])
    
    
    def ask_for_players():
        """
        Primary Author: Alana Burgos 
        Technique: Regular expressions, comprehension or generator expressions 
        
        Ask for one or two player names in a single line and create them.
        Must be in the format of "Bob or Bob and Katy".

        Side effects:
            Prints prompts and reads from the keyboard.

        Returns:
            list[Player]: one Player for one name, two for two names, in
            turn order.
        """
        while True:
            text = input("Who is playing? (e.g. Bob or Bob and Katy): ").strip()

            match = re.fullmatch(r"(\w+)(?:\s+and\s+(\w+))?", text, 
                                    re.IGNORECASE)

            if not match:
                print("Please enter one name, or two names separated by 'and'.")
                continue

            names = [name for name in match.groups() if name]

            if len(names) == 2 and names[0].lower() == names[1].lower():
                print("The two names must be different.")
                continue

            return [Player(name) for name in names]

    def leaderboard(players):
        """Rank all players, giving tied players the same (competition) rank.

        Args:
            players (dict): maps each player's name (str) to their best score (int).

        Returns:
            list of tuple: (rank, name, score), ordered highest score first.

        Primary author: Cassius Waller
        Technique(s) claimed: use of a key function (a lambda) with sorted()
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

    def __str__(self):
        """Return a readable summary of this player's name and total score.

        Primary author: Cassius Waller
        Technique(s) claimed: magic methods other than __init__
        """
        return f"{self.name}: {self.total_score}"
