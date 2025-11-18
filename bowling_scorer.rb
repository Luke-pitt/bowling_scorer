class BowlingScorer
  def initialize
    @rolls = []        # Stores all rolls
    @frame_scores = [] # Stores scores per frame
  end

  def add_roll(roll)
    if !roll.is_a?(Integer) && !roll.is_a?(String)
      raise "Invalid roll input. Must be an integer or 'X' for strike or '/' for spare."

    elsif roll.is_a?(Integer) && (roll < 0 || roll > 9)
      raise "Invalid number of pins. Must be an integer 0-9."

    elsif roll.is_a?(String) && roll != "X" && roll != "/"
      raise "Invalid roll input. Use 'X' for strike or '/' for spare."
      
    else
      @rolls << roll
    end
  end

  def score_frames
    idx = 0
    frame = 0
    @frame_scores = [] # Reset frame scores

    while idx < @rolls.length && frame < 10

      # If it's a strike frame
      if @rolls[idx] == "X"
        # If there are two rolls following the strike
        if idx + 1 < @rolls.length && idx + 2 < @rolls.length
          next_1_roll = @rolls[idx + 1]
          next_2_roll = @rolls[idx + 2]

          # If it's like ["X", 4, 5]
          if next_1_roll.is_a?(Integer) && next_2_roll.is_a?(Integer)
            # If it's like ["X", 5, 5], which is invalid and it should be ["X", 5, "/"]
            if next_1_roll + next_2_roll == 10
              raise "Invalid roll input: use '/' for the second roll if it's a spare."
            # If it's like ["X", 5, 8], which is invalid
            elsif next_1_roll + next_2_roll > 10
              raise "Invalid roll input: total pins in a frame cannot exceed 10."
            end

            curr_frame_score = 10 + next_1_roll + next_2_roll

          # If it's like ["X", "X", 5]
          elsif next_1_roll == "X" && next_2_roll.is_a?(Integer)
            curr_frame_score = 20 + next_2_roll

          # If it's ["X", "X", "X"]
          elsif next_1_roll == "X" && next_2_roll == "X"
            curr_frame_score = 30

          # If it's like ["X", 4, "/"]
          elsif next_1_roll.is_a?(Integer) && next_2_roll == "/"
            curr_frame_score = 20

          # If it's like ["X", "/", 4], which is invalid
          else
            raise "Invalid roll following a strike."
          end

          @frame_scores << curr_frame_score

        else
          # If it's ["X", "/"], which is invalid
          if idx + 1 < @rolls.length && @rolls[idx + 1] == "/"
            raise "Invalid roll following a strike."
          end

          @frame_scores << nil
        end

        # For a strike frame, move one roll index forward
        idx += 1

      else
        # If there isn't a second roll, we can't calculate the frame yet
        if idx + 1 >= @rolls.length
          @frame_scores << nil
          break
        end

        # If the first roll is "/", which is invalid
        if !@rolls[idx].is_a?(Integer)
          raise "Invalid frame: first roll must be integer 0-9."
        end

        first_roll = @rolls[idx]
        second_roll = @rolls[idx + 1]

        # If it's a spare frame
        if second_roll == "/"
          # If there is a roll following the spare
          if idx + 2 < @rolls.length
            next_roll = @rolls[idx + 2]
            # If it's like [4, "/", 5]
            if next_roll.is_a?(Integer)
              curr_frame_score = 10 + next_roll
            # If it's like [4, "/", "X"]
            elsif next_roll == "X"
              curr_frame_score = 20
            # If it's like [4, "/", "/"], which is invalid
            else
              raise "Invalid roll following a spare."
            end
            @frame_scores << curr_frame_score
          else
            @frame_scores << nil
          end

        # If it's a regular frame
        else
          if second_roll.is_a?(Integer)
            # If it's like [5, 5], which is invalid and it should be [5, "/"]
            if first_roll + second_roll == 10
              raise "Invalid roll input: use '/' for the second roll if it's a spare."
            # If it's like [5, 8], which is invalid
            elsif first_roll + second_roll > 10
              raise "Invalid roll input: total pins in a frame cannot exceed 10."
            end

            curr_frame_score = first_roll + second_roll
            @frame_scores << curr_frame_score

          else
            raise "Invalid roll input: second roll must be an integer 0-9 or '/'."
          end
        end

        # For a regular or spare frame, move two roll indexes forward
        idx += 2
      end

      frame += 1
    end

    return @frame_scores
  end
end


if __FILE__ == $0
  # Example usage:
  [
    [4, 5, "X", 8],
    [4, 5, "X", 8, 1]
  ].each do |rolls|
    # Initialize the BowlingScorer Class
    scorer = BowlingScorer.new
    rolls.each { |r| scorer.add_roll(r) }
    p scorer.score_frames
  end
end