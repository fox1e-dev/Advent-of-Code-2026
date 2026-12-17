"""Day 2: Fulminating Farmland"""

import collections

# roygbv
# travel to next wp, keep the last one somewhere, increment by travelled distance
# Count distance to travel using the last waypoint, increment by said distance, replace last waypoint, repeat
# waypoint same colour as last - travel whole sequence distance (6)
# waypoint colours numbers - 0 1 2 3 4 5


def increment(next_wp: str, last_wp: str) -> int:
    """Return distance between last/current and next"""
    pattern = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    current_n = pattern[last_wp]
    next_n = pattern[next_wp]

    # Distance to next wp, in any direction
    dist = next_n - current_n

    # Robot can only go forward, thus any negative distance is across the boundary
    # Every block is 6 long, so the easiest thing to do is to add the (negative or zero) distance to 6
    if dist > 0:
        return dist
    else:
        return 6 + dist


def follow_program(program: str, start_wp: str = "r") -> int:
    """Returns distance travelled by the program."""
    distance = 0
    last_wp = start_wp

    for next_wp in program:
        distance += increment(next_wp, last_wp)

        last_wp = next_wp

    return distance


def rearrange(program: str, start_wp: str = "r") -> str:
    """Returns program rearranged for the highest possible travelled distance"""

    # Use distance() to determine the next waypoint that would take the robot the furthest
    # Remove used waypoint from original program and append it to new program

    new_program = ""

    last_wp = start_wp
    # We don't need the exact sequence of the original program since we are to rearrange it
    # The easiest way to keep track is a Counter
    program_counter = collections.Counter(program)

    while (+program_counter).total() > 0:
        distances = collections.Counter()

        # Get possible distances
        for colour in list(+program_counter):
            distances[colour] = increment(colour, last_wp)

        # Choose the waypoint that would get the robot furthest
        next_wp = str(distances.most_common(1)[0][0])

        # Append all occurrences, since a waypoint of the same colour is the longest distance (whole block)
        for wp in range(program_counter[next_wp]):
            new_program = new_program + next_wp
            program_counter.subtract(next_wp)

    return new_program


def main(filepath: str = "in/input_02-1.txt") -> None:
    """Run the solution"""
    with open(filepath, "r") as f:
        program = f.readline().strip()

    print("Distance travelled: " + str(follow_program(program)))

    # Part 2
    print("Distance travelled rearranged: " + str(follow_program(rearrange(program))))


if __name__ == "__main__":
    main()
