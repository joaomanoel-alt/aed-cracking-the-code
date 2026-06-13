def has_cycle(graph: dict[str, list[str]]) -> bool:
    visited = set()
    visiting = set()

    for start in graph:
        if start in visited:
            continue

        stack = [(start, 0)]
        visiting.add(start)

        while stack:
            node, index = stack[-1]
            neighbors = graph.get(node, [])

            if index >= len(neighbors):
                visiting.remove(node)
                visited.add(node)
                stack.pop()
                continue

            neighbor = neighbors[index]
            stack[-1] = (node, index + 1)

            if neighbor in visiting:
                return True

            if neighbor not in visited:
                visiting.add(neighbor)
                stack.append((neighbor, 0))

    return False