class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        count={}
        for x in answers:
            count[x] = count.get(x,0)+1
        total=0
        for x in count:
            group= x+1
            rabbits=count[x]
            total+=((rabbits+group-1)//group)*group
        return total