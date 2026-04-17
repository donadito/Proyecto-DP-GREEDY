# @author José Donado

def knapsack(weights, values, W):
    n = len(weights)
    
    # Crear tabla DP
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    # Llenado bottom-up
    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i-1] > w:
                dp[i][w] = dp[i-1][w]
            else:
                dp[i][w] = max(
                    dp[i-1][w],
                    dp[i-1][w - weights[i-1]] + values[i-1]
                )
    
    return dp[n][W]


# Instancia
if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    W = 5
    
    print("Valor máximo:", knapsack(weights, values, W))