class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        arr=[]
        c=0
        ccount=0
        n=1
        summ=sum(nums)
        countt=len(nums)
        for i in range(len(nums)):
            c+=nums[i]
            ccount+=1
            if ccount==countt:
                ad=abs(c//ccount)
            else:
                ad=abs((c//ccount) - (summ-c)//(countt-ccount))
            arr.append(ad)
        q=float('inf')
        for j in range(len(arr)):
            if arr[j] < q:
                q=arr[j]
                w=j
        return w