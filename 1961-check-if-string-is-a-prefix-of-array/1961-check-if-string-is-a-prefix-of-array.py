class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        str2=""
        for i in words:
            str2+=i
            if str2==s:
                return True
        return False