"""Day 3: Foggy Forest"""

# start top left - 0; 0
#
# go across the line y1 to the first tree - note the x1 coordinate
# continue to next tree and note the x2 coordinate of that
# derive y2 from the distance between x1, x2, and y1: y2 = y1+(x2-x1)
# check for trees at x1;y2 and x2;y2 - if present, there is a square
#
# edge case: last element in line is a tree - possibly a false positive as square - solve by starting from index + 1
# and catching index error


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


def count_trees(lines: list[str]) -> int:
    """Count trees in map

    Args:
        lines: forest map in the form of a list of strings

    Returns:
        int: number of trees in the map
    """
    tree_map = [list(map(detect_tree, line.strip())) for line in lines]

    squares = 0
    for y1, line in enumerate(tree_map):
        enum_line = list(enumerate(line))
        for x1, first_item in enum_line:
            if first_item:
                for x2, second_item in enum_line[x1 + 1 :]:
                    if second_item:
                        y2 = y1 + (x2 - x1)
                        try:
                            if tree_map[y2][x1] and tree_map[y2][x2]:
                                squares += 1
                        except IndexError:
                            # when the index is out of range there can be no trees, thus no squares
                            if (
                                y2 >= len(lines)
                            ):  # len() returns number of elements, which is higher than max index
                                pass
                            else:
                                raise

    return squares


def main(filepath: str = "in/input_03-1.txt") -> None:
    """Run the solution"""
    with open(filepath, "r") as f:
        lines = f.readlines()

    print("Squares: " + str(count_trees(lines)))

    # # Part 2
    # print("Squares: " + str(count_trees(lines)))


if __name__ == "__main__":
    main()
