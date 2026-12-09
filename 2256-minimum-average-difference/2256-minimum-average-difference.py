class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix=[0]*len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=prefix[i-1]+nums[i]
        n=len(nums)
        a=[]
        k=0
        min_avg_diff=float('inf')
        if len(nums)==1:
            return 0
        for i in range(len(nums)-1):
            # print(((prefix[i]//(i+1))))
            # print((prefix[-1]-prefix[i]))
            avg_diff=abs((((prefix[i]//(i+1))-((prefix[-1]-prefix[i])//(n-(i+1))))))
            if avg_diff==0:
                return i
            print(min_avg_diff)
            if avg_diff<min_avg_diff:
                k=i
                print("k:",k)
                min_avg_diff=avg_diff
        print(k)
        if prefix[-1]//n<min_avg_diff:
            k=n-1
            
        return k
    