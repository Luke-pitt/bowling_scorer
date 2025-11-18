# Bowling Scorer (Python & Ruby)

This is a small bowling score calculator. The main implementation is in Python, and I also rewrote the same logic in Ruby to get more familiar with the language. 

## Features

- Handles strikes, spares, and regular frames
- Follows standard scoring rules including bonus rolls
- Returns `None` (Python) / `nil` (Ruby) for incomplete frames
- Includes solid validation for the roll sequences
- Designed to be readable and easy to follow

## Requirements

- Python 3.10.10
- Ruby+Devkit 3.2.9-1 (x64)

## Files

- `bowling_scorer.py` — main Python version
- `test_bowling_scorer.py` — union tests
- `bowling_scorer.rb` — Ruby version with the same structure

## Running Tests

Python:
```
python test_bowling_scorer.py
```

Ruby:
```
ruby bowling_scorer.rb
```

## Thoughts

This was a great exercise. The rules of bowling aren't too complicated, but translating them into code ended up involving more edge cases than I expected, especially the consecutive strikes, spares, and making sure incomplete frames return `None`/`nil` instead of a score.

Working through these small details helped me think thoroughly about control flow and validation, and it was also a nice chance to write my first Ruby code! 