class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        inc = 1  # length ending here with arr[i-1] < arr[i]
        dec = 1  # length ending here with arr[i-1] > arr[i]

        for i in range(1, len(arr)):
            if arr[i] > arr[i - 1]:
                inc = dec + 1
                dec = 1
            elif arr[i] < arr[i - 1]:
                dec = inc + 1
                inc = 1
            else:
                inc = 1
                dec = 1
            res = max(res, inc, dec)

        return res