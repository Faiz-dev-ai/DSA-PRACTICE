class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        answer = []
        candidates.sort()

        def generate(index, current, total):
            if total == target:
                answer.append(current.copy())
                return

            if total > target or index == len(candidates):
                return

            # Take
            current.append(candidates[index])
            generate(index + 1, current, total + candidates[index])
            current.pop()

            # Don't take — skip duplicates
            next_index = index + 1

            while (
                next_index < len(candidates)
                and candidates[next_index] == candidates[index]
            ):
                next_index += 1

            generate(next_index, current, total)

        generate(0, [], 0)
        return answer
        