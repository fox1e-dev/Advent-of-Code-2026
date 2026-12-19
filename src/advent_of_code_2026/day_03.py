"""Day 3: Foggy Forest"""

import dataclasses
import math

# start top left - 0; 0
#
# go across the line y1 to the first tree - note the x1 coordinate
# continue to next tree and note the x2 coordinate of that
# derive y2 from the distance between x1, x2, and y1: y2 = y1+(x2-x1)
# check for trees at x1;y2 and x2;y2 - if present, there is a square
#
# edge case: last element in line is a tree - possibly a false positive as square - solve by starting from index + 1
# and catching index error


@dataclasses.dataclass
class Square:
    """It's a square. It has 4 points specified with integer tuples."""

    point_a: tuple[int, int]
    point_b: tuple[int, int]
    point_c: tuple[int, int]
    point_d: tuple[int, int]

    def __iter__(self):
        for field in dataclasses.fields(self):
            yield getattr(self, field.name)


def detect_tree(item: str) -> bool:
    """Return true if tree, otherwise False

    Args:
        item: "#" or ".", "#" marks a tree

    Returns:
        bool: Tree present
    """
    if item == "#":
        return True
    else:
        assert item == "."
        return False


# Part 1
def count_tree_squares(tree_map: list[list[bool]]) -> int:
    """Count tree squares in map

    Args:
        tree_map: forest map in the form of a list of Bools

    Returns:
        int: number of tree squares in the map
    """
    squares = 0
    for y1, line in enumerate(tree_map):
        enum_line = list(enumerate(line))

        for x1, first_item in enum_line:
            if first_item:
                for x2, second_item in enum_line[x1 + 1 :]:
                    if second_item:
                        y2 = y1 + (x2 - x1)

                        if y2 >= len(tree_map):
                            continue

                        if tree_map[y2][x1] and tree_map[y2][x2]:
                            squares += 1

    return squares


# Part 2
def get_whole_square(
    coords_1: tuple[int, int], coords_2: tuple[int, int]
) -> Square | None:
    """Get square points in square using x and y distances of the first two

    Returns:
        Square | None: None if any coordinate is negative, otherwise square
    """
    x1 = coords_1[0]
    y1 = coords_1[1]
    x2 = coords_2[0]
    y2 = coords_2[1]

    dist_y = y2 - y1
    dist_x = x2 - x1

    # when the last movement was right go left
    x3 = int(x2 - math.copysign(1, dist_x) * dist_y)
    y3 = y2 + abs(dist_x)

    x4 = int(x1 - math.copysign(1, dist_x) * dist_y)
    y4 = y1 + abs(dist_x)

    if min([x1, x2, x3, x4, y1, y2, y3, y4]) < 0:
        return None

    return Square(coords_1, coords_2, (x3, y3), (x4, y4))


def count_rotated_tree_squares(tree_map: list[list[bool]]) -> int:
    """Count tree squares in map, including rotated ones

    Args:
        tree_map: forest map in the form of a list of lists of bools

    Returns:
        int: number of tree squares in the map
    """

    # Vertical distance becomes horizontal, horizontal distance becomes vertical
    # y2_1 = y1_1 + abs(x2_1 - x1_1) # Going top down - can only go down (y increases)
    # x1_2 = x1_1 - (y2_1 - y   1_1)

    squares = 0
    enum_map = tuple(enumerate(tree_map))

    for y1, line in enum_map:
        for x1, first_item in enumerate(line):
            if first_item:
                point_a = (x1, y1)

                for y2, line_2 in enum_map[y1:]:
                    split_line_2_at = x1 + 1 if y2 == y1 else 0
                    enum_line_2 = list(enumerate(line_2))[split_line_2_at:]
                    for x2, second_item in enum_line_2:
                        if second_item:
                            point_b = (x2, y2)

                            squares = rotated_squares_increment(
                                point_a, point_b, squares, tree_map
                            )

    return squares


def rotated_squares_increment(
    point_a: tuple[int, int],
    point_b: tuple[int, int],
    squares: int,
    tree_map: list[list[bool]],
) -> int:
    """Rotated square counter increment logic

    Args:
        point_a: first point in square
        point_b: second point in square
        squares: current square counter value
        tree_map: forest map in the form of a list of lists of bools

    Returns:
        int: new square counter value
    """
    # technically yes, but not what we are looking for
    assert point_a != point_b

    square = get_whole_square(point_a, point_b)

    if rotated_square_increment_checks(square, tree_map) and all(
        tree_map[i[1]][i[0]] for i in square
    ):
        squares += 1

    return squares


def rotated_square_increment_checks(
    square: Square | None, tree_map: list[list[bool]]
) -> bool:
    """Checks for rotated square increment

    Args:
        square (Square | None): found quare
        tree_map (list[list[bool]]): forest map in the form of a list of lists of bools

    Returns:
        bool: checks passed

    """
    # check Square was returned correctly
    if square is None:
        return False

    # Check y of next point is either same or higher (lower on map)
    if min([square.point_c[1], square.point_d[1]]) < square.point_b[1]:
        return False

    # Check the next point was not already processed
    if (min([square.point_c[1], square.point_d[1]]) <= square.point_b[1]) and (
        min([square.point_c[0], square.point_d[0]]) < square.point_b[0]
    ):
        return False

    # when the index is out of range there can be no trees, thus no squares
    if max([int(i[0]) for i in square]) >= len(tree_map[square.point_a[1]]) or max(  # noqa: SIM103
        [int(i[1]) for i in square]
    ) >= len(
        tree_map
    ):  # len() returns number of elements, which is higher than max index
        return False

    return True


def main(filepath: str = "in/input_03-1.txt") -> None:
    """Run the solution"""
    with open(filepath, "r") as f:
        lines = f.readlines()

    # Convert strings to grid of bools
    tree_map = [list(map(detect_tree, line.strip())) for line in lines]

    print("Squares: " + str(count_tree_squares(tree_map)))

    # Part 2
    print("Rotated squares: " + str(count_rotated_tree_squares(tree_map)))
