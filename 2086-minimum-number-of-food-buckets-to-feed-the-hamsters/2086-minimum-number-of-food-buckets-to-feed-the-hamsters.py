class Solution:
    def minimumBuckets(self, h: str) -> int:
        if 'HHH' in h or h.startswith('HH') or h.endswith('HH') or '.' not in h:
            return -1
        a=list(h)
        print(a)
        for i in range(len(a)-1):
            if a[i]=='H':
                print(a[i-1],a[i],a[i+1])
                if a[i+1]=='.' and a[i-1]!='x':
                    a[i+1]='x'
                else:
                    if a[i-1]=='.':
                        a[i-1]='x'
                
        print(a)
        if a[0]=='H':
            if a[1]=='.':
                a[1]=='x'

        if h[-1]=='H':
            if a[-2]!='x':
                a[-2]='x'
        print(a)
        return a.count("x")
        
        