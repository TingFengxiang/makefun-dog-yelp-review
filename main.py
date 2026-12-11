#!/usr/bin/env python3
"""Entry for make.fun "Your Dog's One-Line Yelp Review of Living With You" bounty.

Prints the entry text (one line, 168 characters, under the 199-character cap)."""

# The line is built from its beats, so the review's shape is visible
# in the code as well as in the line:
#   - the rating: four stars out of five
#   - the complaint: human leaves smelling of other dogs, plus the bath
#   - the thing it keeps coming back for: the 6 p.m. cheese tax, paid on time, and a warm bed
STARS = "\u2605\u2605\u2605\u2605\u2606 \u2014"
GRUMBLE = "Human leaves at 8 smelling of other dogs,"
LOYALTY = "but the 6 p.m. cheese tax is always paid on time and the bed is warm. Would nap here again."
PENALTY = "One star off for the bath."

def main():
    # Join the beats with a single space: the printed line is identical.
    print(" ".join([STARS, GRUMBLE, LOYALTY, PENALTY]))


if __name__ == "__main__":
    main()
