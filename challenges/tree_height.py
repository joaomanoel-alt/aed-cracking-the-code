from data_structures.node import Node


def tree_height(root: Node | None) -> int:
    
    if root is None:
        return -1

    height = -1
    queue = [root]
    index = 0

    while index < len(queue):
        level_size = len(queue) - index
        height += 1

        for _ in range(level_size):
            node = queue[index]
            index += 1

            left = node.get_left_child()
            right = node.get_right_child()

            if left is not None:
                queue.append(left)

            if right is not None:
                queue.append(right)

    return height