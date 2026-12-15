class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        l={}
        list1=[]
        for i in nums:
            if i not in l:
                l[i]=1
            else:
                l[i]+=1
        m=l.values()
        y=l.keys()
        pairs=sorted(zip(m,y),reverse=True)
        vals=[p[0] for p in pairs]
        keys=[p[1] for p in pairs]
        z=0
        while z<k:
            list1.append(keys[z])
            z+=1
        return list1