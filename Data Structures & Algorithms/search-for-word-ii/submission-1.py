class Solution:
    class TrieNode:
        def __init__(self):
            self.children: dict[str, "Solution.TrieNode"] = {}
            self.word: str | None = None

    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        root = self.TrieNode()
        for w in words:
            node = root
            for ch in w:
                if ch not in node.children:
                    node.children[ch] = self.TrieNode()
                node = node.children[ch]
            node.word = w

        rows, cols = len(board), len(board[0])
        result: list[str] = []

        def dfs(r: int, c: int, parent: "Solution.TrieNode") -> None:
            ch = board[r][c]
            node = parent.children.get(ch)
            if node is None:
                return

            if node.word is not None:
                result.append(node.word)
                node.word = None

            board[r][c] = "#"

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, node)

            board[r][c] = ch

            # if not node.children and node.word is None:
            #     del parent.children[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result