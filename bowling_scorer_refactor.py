class BowlingScorer:
    """
    Bowling score calculator.

    - Input rolls are ints (0-9), 'X' for strike, '/' for spare.
    - score_frames() returns a list of frame scores (or None for frames
      that cannot yet be fully scored, e.g. waiting on bonus rolls).
    """

    def __init__(self):
        self.rolls = []

    def add_roll(self, roll):
        """Add a single roll with basic validation."""
        if isinstance(roll, int):
            if roll < 0 or roll > 9:
                raise ValueError("Invalid number of pins. Must be an integer 0-9.")
        elif isinstance(roll, str):
            if roll not in ("X", "/"):
                raise ValueError("Invalid roll input. Use 'X' for strike or '/' for spare.")
        else:
            raise ValueError("Invalid roll input. Must be an integer or 'X' for strike or '/' for spare.")
        self.rolls.append(roll)

    def pins_for_bonus_roll(self, idx):
        """
        Convert a single bonus roll at the index to its pin count.

        - Integers are returned as-is.
        - "X" (strike) counts as 10.
        - "/" (spare) counts as the pins needed to bring the frame to 10, so will check on the previous roll.
        """
        roll = self.rolls[idx]

        if isinstance(roll, int):
            return roll

        if roll == "X":
            return 10

        if roll == "/":
            prev = self.rolls[idx - 1]
            # If it's like ["X", "/"], or ["/", "/"], which is invalid
            if not isinstance(prev, int):
                raise ValueError("Invalid frame: Spare must follow an integer roll in the same frame.")

            # Pins knocked down by "/" is whatever is needed to make 10 in the frame
            return 10 - prev

        raise ValueError("Invalid roll value.")

    def strike_frame_score(self, roll_idx):
        """Score a strike frame starting at roll_index, or return None if incomplete."""
        base_score = 10

        # If there are not two more rolls following the strike, we can't calculate the frame yet
        if roll_idx + 1 >= len(self.rolls) or roll_idx + 2 >= len(self.rolls):
            return None

        bonus_1 = self.pins_for_bonus_roll(roll_idx + 1)
        bonus_2 = self.pins_for_bonus_roll(roll_idx + 2)

        return base_score + bonus_1 + bonus_2

    def spare_frame_score(self, roll_idx):
        """Score a spare frame starting at roll_index, or return None if incomplete."""
        base_score = 10
        # The index parsed here is for the first roll of the frame and the second roll is "/",
        # so the bonus roll is the one after the second roll.
        bonus_idx = roll_idx + 2

        # If there is not a roll following the spare, we can't calculate the frame yet
        if bonus_idx >= len(self.rolls):
            return None

        bonus_score = self.pins_for_bonus_roll(bonus_idx)
        return base_score + bonus_score

    def regular_frame_score(self, roll_idx):
        """Score a regular (non-strike, non-spare) frame."""
        first_roll, second_roll = self.rolls[roll_idx], self.rolls[roll_idx + 1]

        if not isinstance(first_roll, int) or not isinstance(second_roll, int):
            raise ValueError("Invalid roll input: roll must be an integer 0-9.")

        frame_score = first_roll + second_roll

        # If it's like [5, 8], which is invalid
        if frame_score > 10:
            raise ValueError("Invalid roll input: total pins in a frame cannot exceed 10.")

        # If it's like [5, 5], which is invalid and it should be [5, "/"]
        if frame_score == 10:
            raise ValueError("Invalid roll input: use '/' for the second roll if it's a spare.")

        return frame_score

    def score_frames(self):
        """
        Return a list of scores for the frames that have been bowled so far.

        Each element is either:
        - an integer frame score, or
        - None if the frame's score can't be calculated yet
          (e.g., missing bonus rolls for a strike/spare)
        """
        roll_idx, frame = 0, 0
        scores = []

        while roll_idx < len(self.rolls) and frame < 10:
            roll = self.rolls[roll_idx]

            # If it's a strike frame
            if roll == "X":
                frame_score = self.strike_frame_score(roll_idx)
                scores.append(frame_score)
                # For a strike frame, move one roll index forward
                roll_idx += 1

            # If it's a regular or spare frame
            else:
                # If there isn't a second roll, we can't calculate the frame yet
                if roll_idx + 1 >= len(self.rolls):
                    scores.append(None)
                    break

                # If the first roll in any frame is "/", which is invalid
                if not isinstance(roll, int):
                    raise ValueError("Invalid frame: first roll must be an integer 0-9.")
                
                second_roll = self.rolls[roll_idx + 1]

                # If it's a spare frame
                if second_roll == "/":
                    frame_score = self.spare_frame_score(roll_idx)
                    scores.append(frame_score)

                # If it's a regular frame
                else:
                    frame_score = self.regular_frame_score(roll_idx)
                    scores.append(frame_score)

                # For a regular or spare frame, move two roll indexes forward
                roll_idx += 2

            # Move on to the next frame
            frame += 1

        return scores


def main(rolls):
    scorer = BowlingScorer()
    for roll in rolls:
        scorer.add_roll(roll)
    return scorer.score_frames()


if __name__ == "__main__":
    # Example usage:
    rolls_1 = [4, 5, "X", 8]
    rolls_2 = [4, 5, "X", 8, 1]
    print(main(rolls_1))  # [9, None, None]
    print(main(rolls_2))  # [9, 19, 9]
