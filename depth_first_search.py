def dfs(matrix, n):
    number_of_nodes = len(matrix)
    if n < 0 or n > (number_of_nodes -1):
        return
    stack = [n]
    visited = []
    while stack:
        node =stack.pop()
        if node in visited:
            continue
        visited.append(node)
        for index, conn in enumerate(matrix[node]):
            if conn == 1:
                stack.append(index)
    print(visited)


    

    
dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]], 1)
dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0]], 3)
dfs([[0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 0]], 3)
dfs([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], 3)
dfs([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], 0)
