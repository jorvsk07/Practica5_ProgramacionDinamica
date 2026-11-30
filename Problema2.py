# 1. Recursividad ingenua - O(S^n) tiempo | O(n) espacio
def cambio_rec(monedas, monto):
    if monto == 0:
        return 0
    if monto < 0:
        return float('inf')
    
    min_monedas = float('inf')
    for m in monedas:
        res = cambio_rec(monedas, monto - m)
        if res != float('inf'):
            min_monedas = min(min_monedas, res + 1)
            
    return min_monedas

# 2. Memoización (Top-Down) - O(n * S) tiempo | O(n) espacio
def cambio_memo(monedas, monto, memo=None):
    if memo is None:
        memo = {}
    if monto in memo:
        return memo[monto]
    if monto == 0:
        return 0
    if monto < 0:
        return float('inf')
    
    min_monedas = float('inf')
    for m in monedas:
        res = cambio_memo(monedas, monto - m, memo)
        if res != float('inf'):
            min_monedas = min(min_monedas, res + 1)
            
    memo[monto] = min_monedas
    return min_monedas

# 3. Tabulación (Bottom-Up) - O(n * S) tiempo | O(n) espacio
def cambio_tab(monedas, monto):
    dp = [float('inf')] * (monto + 1)
    dp[0] = 0
    
    for i in range(1, monto + 1):
        for m in monedas:
            if i - m >= 0:
                dp[i] = min(dp[i], dp[i - m] + 1)
                
    return dp[monto] if dp[monto] != float('inf') else -1

# Ejemplo de uso
monedas = [1, 2, 5]
monto = 11
res_rec = cambio_rec(monedas, monto)
res_memo = cambio_memo(monedas, monto)
print("Cambio:", res_rec if res_rec != float('inf') else -1,
      res_memo if res_memo != float('inf') else -1,
      cambio_tab(monedas, monto))
