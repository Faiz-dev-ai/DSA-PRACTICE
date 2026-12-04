class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        answer = []
        def generate(start,current,total):
            #base case 
            if len(current) == k:
                if total == n:
                    answer.append(current.copy())
                return

                
            for index in range(start,10):
                current.append(index)
                generate(index+1,current,total+index)
                current.pop()
        generate(1,[],0)
        return answer



