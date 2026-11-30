# 1. Recursividad ingenua - O(2^(m+n)) tiempo | O(m+n) espacio
def lcsq_rec(s1, s2, m, n):
    if m == 0 or n == 0:
        return 0
    if s1[m - 1] == s2[n - 1]:
        return 1 + lcsq_rec(s1, s2, m - 1, n - 1)
    return max(lcsq_rec(s1, s2, m - 1, n), lcsq_rec(s1, s2, m, n - 1))

# 2. Memoización (Top-Down) - O(m * n) tiempo | O(m * n) espacio
def lcsq_memo(s1, s2, m, n, memo=None):
    if memo is None:
        memo = {}
    if (m, n) in memo:
        return memo[(m, n)]
    if m == 0 or n == 0:
        return 0
    
    if s1[m - 1] == s2[n - 1]:
        res = 1 + lcsq_memo(s1, s2, m - 1, n - 1, memo)
    else:
        res = max(lcsq_memo(s1, s2, m - 1, n, memo), lcsq_memo(s1, s2, m, n - 1, memo))
        
    memo[(m, n)] = res
    return res

# 3. Tabulación (Bottom-Up) - O(m * n) tiempo | O(m * n) espacio
def lcsq_tab(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                
    return dp[m][n]

# Ejemplo de uso
s1, s2 = "AGGTAB", "GXTXAYB"
print("LCSq:", lcsq_rec(s1, s2, len(s1), len(s2)),
      lcsq_memo(s1, s2, len(s1), len(s2)),
      lcsq_tab(s1, s2))
