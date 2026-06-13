from data_structures.node import Node


def lowest_common_ancestor(
    root: Node | None,
    value1: int,
    value2: int,
) -> int:
    current = root

    while current is not None:
        value = current.get_value()

        if value1 < value and value2 < value:
            current = current.get_left_child()
        elif value1 > value and value2 > value:
            current = current.get_right_child()
        else:
            return value

    return None
