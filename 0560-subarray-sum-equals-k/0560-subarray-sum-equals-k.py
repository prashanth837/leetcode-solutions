class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix=0
        freq={0:1}
        c=0
        for i in nums:
            prefix+=i
            req=prefix-k
            if req in freq:
                c+=freq[req]
            if prefix in freq:
                freq[prefix]+=1
            else:
                freq[prefix]=1
        return c
