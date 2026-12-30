class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l=[]
        for i in arr:
            count =0
            for j in arr:
                if i==j:
                    count+=1
            if count==1:
                l.append(i)
        if len(l)<k:
            return ""
        return l[(k-1)]