"""The Hundred-Play Pitch Jam - a beach stall rebuilt by every tide.

This program carries my entry for the make.fun bounty 'The
Hundred-Play Pitch Jam' (stephenc98), which asks for exactly
four lines pitching an original game: a Name, a Hook in one
sentence, a Core loop covering the first 30 seconds of play,
and a Why replay line, all within 120 words or 800 characters
of plain text, judged replayability first, then originality,
clarity and how buildable the idea is as a small game.

My game is TIDEPOOL TYCOON, a food stall on a beach that floods
every single night. The flood is the whole design: it wipes the
shop, moves the sand, and forces a rebuild at dawn, so the loop
a player learns in thirty seconds is the same loop that makes
run number one hundred different from run number one.

Replay comes from systems, not from a promise. Tide, weather
and customers reshuffle each run, and yesterday's leftover stock
is never waste: it becomes bait for better fish, fuel for a
faster grill, or tomorrow's special for a braver crowd, so every
ending hands the next morning a different starting hand.

Revised for the final push: the first thirty seconds stay
physical — drag, catch, serve — because a core loop a player
can act out before the tide timer fills is what makes the pitch
buildable as a small game rather than a pretty paragraph.
"""

from pathlib import Path

ENTRY = (
    "Name: TIDEPOOL TYCOON\n"
    "Hook: You run a food stall on a beach that floods every night, "
    "so every dawn is a new shop built on new sand.\n"
    "Core loop: In the first 30 seconds you drag your stall to dry "
    "sand, catch three fish, and serve the first swimmer before the "
    "tide timer fills.\n"
    "Why replay: Tide, weather and customers reshuffle every run, "
    "and leftover stock becomes bait, fuel or tomorrow's special — "
    "never the same beach twice."
)


def pitch_still_has_four_parts(text: str) -> bool:
    """Check the pitch still keeps its four labelled lines.

    The entry only counts if it stays at exactly four lines, opens
    with the game's name, gives the hook in a single sentence,
    puts the stall-dragging, fish-catching first thirty seconds
    in the core loop line, and ends on the replay line where the
    reshuffled tide and the recycled leftovers do their work.
    """
    lines = text.split("\n")
    return (
        len(lines) == 4
        and lines[0].startswith("Name: TIDEPOOL TYCOON")
        and lines[1].startswith("Hook:")
        and lines[2].startswith("Core loop:")
        and lines[3].startswith("Why replay:")
    )


def main() -> None:
    if not pitch_still_has_four_parts(ENTRY):
        raise SystemExit("entry no longer keeps the four-line format")
    if len(ENTRY) > 800 or len(ENTRY.split()) > 120:
        raise SystemExit("entry exceeds the 120 word / 800 character gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
