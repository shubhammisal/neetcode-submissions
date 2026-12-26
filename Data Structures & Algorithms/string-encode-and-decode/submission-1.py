class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ''

        for i in strs:
            l = len(i)
            encoded_str = encoded_str + str(l) + '#' + i

        return encoded_str

    def decode(self, s: str) -> List[str]:

        decoded_lst = []
        
        i = 0

        while i < len(s):
            j = i

            while s[j] != '#':
                j += 1

            l = int(s[i:j])

            start = j + 1
            end = start + l

            decoded_lst.append(s[start:end])

            i = end

            
        return decoded_lst
