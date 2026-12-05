class Solution:

  def isMatch(self, s: str, p: str) -> bool:
    memo = {}

    def dfs(i: int, j: int) -> bool:
      if (i, j) in memo:
        return memo[(i, j)]
      if j == len(p):
        return i == len(s)

      matched = i < len(s) and (p[j] == s[i] or p[j] == ".")

      if j + 1 < len(p) and p[j + 1] == "*":
        # Two choices for '*':
        # 1) Use '*' as zero occurrences -> advance pattern by 2 (skip x*)
        # 2) If current char matched, use '*' once -> advance s by 1, keep j
        ans = dfs(i, j + 2) or (matched and dfs(i + 1, j))
      else:
        ans = matched and dfs(i + 1, j + 1)

      memo[(i, j)] = ans
      return ans

    return dfs(0, 0)