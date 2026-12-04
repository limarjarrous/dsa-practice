class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        path = []

        def backtrack(index, curr):
            if curr == target:
                result.append(path[:])
                return
            
            if index == len(candidates) or curr > target:
                return

            path.append(candidates[index])
            backtrack(index, curr + candidates[index])
            path.pop()

            backtrack(index + 1, curr)


        backtrack(0, 0)
        return result

