class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        
        prefix_sum=arr[0]
        is_even=arr[0]%2==0
        freq={}
        if is_even:
            freq['e']=1
            freq['o']=0
            c=0
        else:
            freq['o']=1
            freq['e']=0
            c=1
        for i in range(1,len(arr)):
            prefix_sum+=arr[i]
            if prefix_sum%2!=0:
                c+=1
                c+=freq['e']
            else:
                c+=freq['o']
            if prefix_sum%2==0:
                freq['e']+=1
            else:
                freq['o']+=1
        print(freq)
        mod=10**9+7
        return c%mod