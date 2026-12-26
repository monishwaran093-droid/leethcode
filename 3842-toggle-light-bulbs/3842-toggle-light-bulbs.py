class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        print(bulbs)
        ar={}
        for i in range(len(bulbs)):
            if bulbs[i] in ar:
                ar[bulbs[i]]+=1
            else:
                ar[bulbs[i]]=1
        
        ar=[key for key,value in ar.items() if value %2!=0]
        ar.sort()
        return ar