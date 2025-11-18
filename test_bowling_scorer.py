from bowling_scorer import Bowling_Scorer


def test_simple_game():
    rolls = [4, 5, "X", 8, 1]
    scorer = Bowling_Scorer()
    for r in rolls:
        scorer.add_roll(r)
    assert scorer.score_frame() == [9, 19, 9]


def test_all_strikes():
    rolls = ["X"] * 12  # Perfect game
    scorer = Bowling_Scorer()
    for r in rolls:
        scorer.add_roll(r)
    assert scorer.score_frame() == [30] * 10


def test_spare_and_strike():
    rolls = [7, "/", "X", 5]
    scorer = Bowling_Scorer()
    for r in rolls:
        scorer.add_roll(r)
    # Frame 1: spare -> 10 + 10 = 20
    # Frame 2: strike -> 10 + 5 + None = incomplete (None)
    # Frame 3: incomplete (None)
    assert scorer.score_frame() == [20, None, None]


def test_invalid_two_integer_rolls():
    rolls = ["X", 7, 3]
    scorer = Bowling_Scorer()
    for r in rolls:
        scorer.add_roll(r)
    try:
        scorer.score_frame()
        assert False
    except ValueError:
        assert True


if __name__ == "__main__":
    # Run small self-checks without requiring pytest
    test_simple_game()
    test_all_strikes()
    test_spare_and_strike()
    test_invalid_two_integer_rolls()

    print("All tests passed.")
