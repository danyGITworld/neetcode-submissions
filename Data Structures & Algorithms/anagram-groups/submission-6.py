class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs2=[]
        final=[]
        m=set()
        for i in strs:
            s=sorted(i)
            l=''.join(s)
            strs2.append(l)
        pairs=sorted(zip(strs2,strs))
        strs2=[p[0] for p in pairs]
        strs=[p[1] for p in pairs]
        z=-1
        for i,j in enumerate(strs2):
            if j not in m:
                final.append([strs[i]])
                m.add(j)
                z+=1
            else:
                final[z].append(strs[i])
        return final