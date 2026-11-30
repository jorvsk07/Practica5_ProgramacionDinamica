# 1. Recursividad ingenua - O(2^n) tiempo | O(n) espacio
def knapsack_rec(pesos, valores, W, n):
    if n == 0 or W == 0:
        return 0
    if pesos[n - 1] > W:
        return knapsack_rec(pesos, valores, W, n - 1)
    
    incluir = valores[n - 1] + knapsack_rec(pesos, valores, W - pesos[n - 1], n - 1)
    excluir = knapsack_rec(pesos, valores, W, n - 1)
    return max(incluir, excluir)

# 2. Memoización (Top-Down) - O(n * W) tiempo | O(n * W) espacio
def knapsack_memo(pesos, valores, W, n, memo=None):
    if memo is None:
        memo = {}
    if (n, W) in memo:
        return memo[(n, W)]
    if n == 0 or W == 0:
        return 0
    
    if pesos[n - 1] > W:
        res = knapsack_memo(pesos, valores, W, n - 1, memo)
    else:
        incluir = valores[n - 1] + knapsack_memo(pesos, valores, W - pesos[n - 1], n - 1, memo)
        excluir = knapsack_memo(pesos, valores, W, n - 1, memo)
        res = max(incluir, excluir)
        
    memo[(n, W)] = res
    return res

# 3. Tabulación (Bottom-Up) - O(n * W) tiempo | O(n * W) espacio
def knapsack_tab(pesos, valores, W):
    n = len(pesos)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if pesos[i - 1] <= w:
                dp[i][w] = max(valores[i - 1] + dp[i - 1][w - pesos[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]
                
    return dp[n][W]

# Ejemplo de uso
pesos = [2, 3, 4, 5]
valores = [3, 4, 5, 6]
capacidad = 5
print("Mochila:", knapsack_rec(pesos, valores, capacidad, len(pesos)),
      knapsack_memo(pesos, valores, capacidad, len(pesos)),
      knapsack_tab(pesos, valores, capacidad))
