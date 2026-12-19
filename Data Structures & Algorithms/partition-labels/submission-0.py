class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        last_index = {ch: i for i, ch in enumerate(s)}
        res = []
        start = end = 0

        for i, ch in enumerate(s):
            end = max(end, last_index[ch])
            if i == end:
                res.append(end - start + 1)
                start = i + 1

        return res