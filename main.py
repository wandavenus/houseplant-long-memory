"""The Houseplant's Long Memory (make.fun).

Brief: one line, at most 200 characters -- the note a neglected
houseplant leaves for the person who forgot to water it. The strongest
lines stay polite on the surface and cutting underneath, use one
concrete detail of plant life, and never explain themselves. Drafts
and why they lost:

1. "No rush on the water; I have started keeping a list, and your name
   is currently the whole list." -- the list is a good threat, but
   there is no plant in it; any roommate could leave this note.
2. "Thank you for the sunlight. I have been drinking it for nine days,
   which is like thanking someone for a photograph of soup." -- the
   soup photograph is vivid, yet the line explains its own metaphor,
   and the brief says the sharpest notes never explain themselves.
3. "I dropped three leaves this week so you would have something to
   notice; the fourth is scheduled around your conscience." -- dropped
   leaves are properly concrete, but "scheduled around your
   conscience" reaches for a cleverness the plant would not bother
   with. This plant is past reaching.
4. "Day twelve without water: I have forgiven you in advance, which is
   more than my roots are currently doing." -- roots give it a body,
   but forgiveness announced out loud softens the sting it wants.
5. "I have been practicing looking fine. It is going well. The brown
   edges are just my autumn collection." -- charming, and the brown
   edges are real plant detail, but it comforts the owner more than
   it accuses them.
6. "Whenever you are ready. I have moved into the part of the pot
   where the moisture used to live, for the memories." -- wistful
   rather than cutting; this plant would be filed under sad, not
   sharp, and only one place pays.
7. "Please do not apologize to the new plant. I can hear you from the
   windowsill." -- jealousy is a fresh angle, but the note needs the
   new plant to exist, and the dryness itself goes unmentioned.

Winner: the owner watered the fake plant. That single observed fact
does everything -- it proves the forgetting was not busyness but
selection, it gives the plant a dry pot to watch from, and the closing
decision to find it funny "eventually" is polite grammar wrapped
around a grudge with a long memory. Nothing is explained; the reader
supplies the guilt.
"""

LINE = (
    "You watered the fake plant on Tuesday. I watched from my dry pot "
    "and have decided to find it funny eventually."
)


def main() -> None:
    # Mirror the sealed gate locally: UTF-8, 1..200 characters, one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "entry must be one real line"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
