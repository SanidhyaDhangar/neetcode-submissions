class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        trie = {}
        for word in words:
            node = trie
            for ch in word:
                node = node.setdefault(ch, {})
            node["$"] = word

        rows, cols = len(board), len(board[0])
        found = []

        def dfs(r: int, c: int, node: dict) -> None:
            ch = board[r][c]
            nxt = node.get(ch)
            if nxt is None:
                return

            word = nxt.pop("$", None)
            if word is not None:
                found.append(word)

            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, nxt)
            board[r][c] = ch

            if not nxt:
                node.pop(ch, None)

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, trie)

        return found