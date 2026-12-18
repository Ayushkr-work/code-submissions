class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        freq = {}
        n = len(grid)
        repeated = 0
        missing = 0

        for row in grid:
            for i in row:
                freq[i] = freq.get(i, 0) + 1

        for i in range(1, n*n + 1):
            if freq.get(i, 0) == 2:
                repeated = i
            elif freq.get(i, 0) == 0:
                missing = i

        return [repeated, missing]