def alpha_beta(depth, alpha, beta, maximizing):

    if depth == 0:
        return int(input("Enter leaf value: "))

    if maximizing:
        best = float('-inf')

        for i in range(2):
            value = alpha_beta(depth-1, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if alpha >= beta:
                print("Branch Pruned")
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            value = alpha_beta(depth-1, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            if alpha >= beta:
                print("Branch Pruned")
                break

        return best


depth = int(input("Enter tree depth: "))

result = alpha_beta(depth, float('-inf'), float('inf'), True)

print("Optimal value:", result)