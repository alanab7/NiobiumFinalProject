
def score_calculator(number_of_hints, current_total_score, current_best_score):
    """
    Calculate the score based on how many hints the player used.

    One hint earns 100 points. Each additional hint decreases
    the score by 10 points, skipping 90.

    Returns:
        tuple: Updated total score and best score.
    """

    score = 100

    if number_of_hints > 1:
        score = 100 - (number_of_hints * 10)

    if number_of_hints == 2:
        score = 80

    if score < 0:
        score = 0

    current_total_score += score

    if score > current_best_score:
        current_best_score = score

    return (current_total_score, current_best_score)
