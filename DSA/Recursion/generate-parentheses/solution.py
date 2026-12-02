class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        answer = []

        def generate(current, open_count, close_count):
            # Base case
            if len(current) == 2 * n:
                answer.append(current)
                return

            # Choice 1: Add opening bracket
            if open_count < n:
                generate(current + '(', open_count + 1, close_count)

            # Choice 2: Add closing bracket
            if close_count < open_count:
                generate(current + ')', open_count, close_count + 1)

        generate("", 0, 0)
        return answer