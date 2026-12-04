def dfs_n_queens(n):
    if n < 1:
        return []
    # matrix = [[i * 0 for i in range(n)]] * n 
    # print(matrix)
    solutions = []
    stack = []
    for i in range(n):
        stack.append([i])
    # print(stack)
    while stack:
        # pop the first board
        board = stack.pop()
        if len(board) == n:
            solutions.append(board)
           
        else:
            for col in range(n):
                is_valid = True
                #check conflicts
                for row, column in enumerate(board):
                    
                    # vertical conflict
                    if col == column:
                        is_valid = False
                        break
                    # diagonal conflict
                    elif abs(row - len(board)) == abs(col - column):
                        is_valid = False
                        break
                if is_valid:
                    stack.append(board + [col])
    return solutions
                    

                


        
            
dfs_n_queens(4)