class Solution:
    def subsetsWithDup(self, nums):
        #your code goes here
        answer = []
        box = set()
        nums.sort()
        def generate(index,current):
            #base case 
            if index == len(nums):
                #i store that current in the hashmap or hashset and then access the values from there to avoid duplicates 
                box.add(tuple(current))
                
                return
            #take branch 
            current.append(nums[index])
            generate(index+1,current)
            current.pop()
            #dont take branch 
            generate(index+1,current)
        generate(0,[])
        answer = [list(subset) for subset in box]
        return answer



