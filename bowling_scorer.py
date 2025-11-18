class Bowling_Scorer:
    def __init__(self):
        self.rolls = []        # Stores all rolls
        self.frame_scores = [] # Stores scores per frame
    
    def add_roll(self, roll):
        if not isinstance(roll, int) and not isinstance(roll, str):
            raise ValueError("Invalid roll input. Must be an integer or 'X' for strike or '/' for spare.")
        
        elif isinstance(roll, int) and (roll < 0 or roll > 9):
            raise ValueError("Invalid number of pins. Must be an integer 0-9.")
        
        elif isinstance(roll, str) and roll != "X" and roll != "/":
            raise ValueError("Invalid roll input. Use 'X' for strike or '/' for spare.")
        
        else:
            self.rolls.append(roll)
    
    def score_frame(self):
        idx, frame = 0, 0
        self.frame_scores = [] # Reset frame scores

        while idx < len(self.rolls) and frame < 10:

            # If it's a strike frame
            if self.rolls[idx] == "X":

                # If there are two rolls following the strike
                if idx + 1 < len(self.rolls) and idx + 2 < len(self.rolls):
                    next_1_roll, next_2_roll = self.rolls[idx + 1], self.rolls[idx + 2]

                    # If it's like ["X", 4, 5]
                    if isinstance(next_1_roll, int) and isinstance(next_2_roll, int):
                        # If it's like ["X", 5, 5], which is invalid and it should be ["X", 5, "/"]
                        if next_1_roll + next_2_roll == 10:
                            raise ValueError("Invalid roll input: use '/' for the second roll if it's a spare.")
                        # If it's like ["X", 5, 8], which is invalid
                        elif next_1_roll + next_2_roll > 10:
                            raise ValueError("Invalid roll input: total pins in a frame cannot exceed 10.")
                        
                        curr_frame_score = 10 + next_1_roll + next_2_roll

                    # If it's like ["X", "X", 5]
                    elif next_1_roll == "X" and isinstance(next_2_roll, int):
                        curr_frame_score = 20 + next_2_roll

                    # If it's ["X", "X", "X"]
                    elif next_1_roll == "X" and next_2_roll == "X":
                        curr_frame_score = 30

                    # If it's like ["X", 4, "/"]
                    elif isinstance(next_1_roll, int) and next_2_roll == "/":
                        curr_frame_score = 20

                    # If it's like ["X", "/", 4], which is invalid
                    else:
                        raise ValueError("Invalid roll following a strike.")
                    
                    self.frame_scores.append(curr_frame_score)

                else:
                    # If it's ["X", "/"], which is invalid
                    if idx + 1 < len(self.rolls) and self.rolls[idx + 1] == "/":
                        raise ValueError("Invalid roll following a strike.")
                    
                    self.frame_scores.append(None)

                # For a strike frame, move one roll index forward
                idx += 1

            # If it's a regular or spare frame
            else:
                # If there isn't a second roll, we can't calculate the frame yet
                if idx + 1 >= len(self.rolls):
                    self.frame_scores.append(None)
                    break

                # If the first roll is "/", which is invalid
                if not isinstance(self.rolls[idx], int):
                    raise ValueError("Invalid frame: first roll must be an integer 0-9.")
                
                first_roll, second_roll = self.rolls[idx], self.rolls[idx + 1]

                # If it's a spare frame
                if second_roll == '/':
                    # If there is a roll following the spare
                    if idx + 2 < len(self.rolls):
                        next_roll = self.rolls[idx + 2]
                        # If it's like [4, "/", 5]
                        if isinstance(next_roll, int):
                            curr_frame_score = 10 + next_roll
                        # If it's like [4, "/", "X"]
                        elif next_roll == 'X':
                            curr_frame_score = 20
                        # If it's like [4, "/", "/"], which is invalid
                        else:
                            raise ValueError("Invalid roll following a spare.")
                        self.frame_scores.append(curr_frame_score)

                    else:
                        self.frame_scores.append(None)

                # If it's a regular frame
                else:
                    if isinstance(second_roll, int):
                        # If it's like [5, 5], which is invalid and it should be [5, "/"]
                        if first_roll + second_roll == 10:
                            raise ValueError("Invalid roll input: use '/' for the second roll if it's a spare.")
                        # If it's like [5, 8], which is invalid
                        elif first_roll + second_roll > 10:
                            raise ValueError("Invalid roll input: total pins in a frame cannot exceed 10.")
                        
                        curr_frame_score = first_roll + second_roll
                        self.frame_scores.append(curr_frame_score)
                    else:
                        raise ValueError("Invalid roll input: second roll must be an integer 0-9 or '/'.")
                    
                # For a regular or spare frame, move two roll indexes forward
                idx += 2

            frame += 1
            
        return self.frame_scores


def main(rolls):
    # Initialize the Bowling_Scorer Class
    scorer = Bowling_Scorer()
    for roll in rolls:
        scorer.add_roll(roll)
    return scorer.score_frame()


if __name__ == "__main__":
    # Example usage:
    rolls_1 = [4, 5, "X", 8]
    rolls_2 = [4, 5, "X", 8, 1]
    print(main(rolls_1))     # [9, None, None]
    print(main(rolls_2))     # [9, 19, 9]
