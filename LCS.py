# 1. Recursividad ingenua - O(3^(m+n)) tiempo | O(m+n) espacio
def lcs_rec(s1, s2, m, n, contador=0):
    if m == 0 or n == 0:
        return contador
    
    cont_actual = contador
    if s1[m - 1] == s2[n - 1]:
        cont_actual = lcs_rec(s1, s2, m - 1, n - 1, contador + 1)
        
    sin_s1 = lcs_rec(s1, s2, m - 1, n, 0)
    sin_s2 = lcs_rec(s1, s2, m, n - 1, 0)
    
    return max(cont_actual, sin_s1, sin_s2)

# 2. Memoización (Top-Down) - O(m * n * min(m, n)) tiempo | O(m * n * min(m, n)) espacio
def lcs_memo(s1, s2, m, n, contador=0, memo=None):
    if memo is None:
        memo = {}
    estado = (m, n, contador)
    if estado in memo:
        return memo[estado]
    if m == 0 or n == 0:
        return contador
    
    cont_actual = contador
    if s1[m - 1] == s2[n - 1]:
        cont_actual = lcs_memo(s1, s2, m - 1, n - 1, contador + 1, memo)
        
    sin_s1 = lcs_memo(s1, s2, m - 1, n, 0, memo)
    sin_s2 = lcs_memo(s1, s2, m, n - 1, 0, memo)
    
    memo[estado] = max(cont_actual, sin_s1, sin_s2)
    return memo[estado]

# 3. Tabulación (Bottom-Up) - O(m * n) tiempo | O(m * n) espacio
def lcs_tab(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_len = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
                max_len = max(max_len, dp[i][j])
            else:
                dp[i][j] = 0
                
    return max_len

# Ejemplo de uso
a, b = "ABCDGH", "ACDGHR"
print("LCS (Subcadena):", lcs_rec(a, b, len(a), len(b)),
      lcs_memo(a, b, len(a), len(b)),
      lcs_tab(a, b))
