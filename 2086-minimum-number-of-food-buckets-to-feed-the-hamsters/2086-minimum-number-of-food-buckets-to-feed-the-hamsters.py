class Solution:
    def minimumBuckets(self, h: str) -> int:
        if 'HHH' in h or h.startswith('HH') or h.endswith('HH') or '.' not in h:
            return -1
        
        return h.count('H')-h.count('H.H')
        
        