
"""
Check the player's answer by cleaning capitalization, punctuation, and
abbreviations. Compare the cleaned answer with the correct building.

Attributes:
    abbreviations: Maps abbreviated building names to their full names.
    punctuation: Characters removed from the player's input.
"""

import pandas as pd
from score_calculator import score_calculator


class AnswerChecker:
    """
    Clean and validate a player's building guess, then update the score.
    """

    def __init__(self):
        self.abbreviations = pd.Series({
            "lib": "library",
            "mckeldin": "mckeldin library",
            "mckeldin lib": "mckeldin library",
            "irb": "iribe center",
            "iribe": "iribe center",
            "xfinity": "xfinity center",
            "eppley": "eppley recreation center",
            "stamp": "stamp student union",
            "ellicott": "ellicott hall",
            "kirwan": "kirwan hall",
            "esj": "edward st john learning and teaching center"
        })

        self.punctuation = ".,;:!?'-()"

    def clean(self, text):
        """
        
        Primary Author: Lily Wang
        
        Techniques demonstrated: 
            conditional expressions (not to be confused with conditional statements!)

        Lowercase and remove punctuation, then expand abbreviations.

        Args:
            text (str): Raw building name.

        Returns:
            str: Cleaned building name.
        """
        text = text.strip().lower()

        for ch in self.punctuation:
            text = text.replace(ch, " ")

        cleaned = " ".join(text.split())

        # Check the entire answer first to avoid expanding a full
        # building name more than once.

        return self.abbreviations[cleaned] if cleaned in self.abbreviations.index else cleaned

    def answer_validation(self, answer, selections, solution):
        """
        Primary Author: Lily Wang
        
        Validate the player's guess against the correct building.

        Returns:
            tuple: Whether the answer is correct and a feedback message.
        """
        guess = self.clean(answer)

        options = set()
        for name in selections:
            options.add(self.clean(name))

        if guess == self.clean(solution):
            return (True, f"Good job! The building is {solution}.")

        elif guess in options:
            return (False, "Wrong. The building is in the list but not the answer.")

        else:
            return (False, f"'{answer}' is not one of the options.")

    def validate_and_score(self, answer, selections, solution, hints_used,
                           total=0, best=0):
        """
        Primary Author: Lily Wang
        
        Techniques demonstrated: 
            optional parameters and/or keyword arguments;
            sequence unpacking
            
        Validate a guess and update the running score if it is correct.

        Returns:
            tuple: (is_correct, message, total, best)
        """
        is_correct, message = self.answer_validation(
            answer, selections, solution
        )

        if is_correct:
            total, best = score_calculator(hints_used, total, best)

        return (is_correct, message, total, best)
