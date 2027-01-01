class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = []
        for s in strs:
            encode.append(str(len(s)))
            encode.append("#")
            encode.append(s)
        return "".join(encode)

    def decode(self, s: str) -> List[str]:
        result = []
        left = 0
        right = 0
        while left < len(s):
            right = left
            while s[right] != "#":
                right += 1
            number = int(s[left:right])

            start = right + 1

            result.append(s[start: start + number])
            
            left = start + number
        
        return result







