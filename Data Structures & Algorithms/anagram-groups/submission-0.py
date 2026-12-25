class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana = {}

        for i in strs:
            wrd = "".join(sorted(list(i)))
            
            if wrd in ana:
                ana[wrd].append(i)
            else:
                ana[wrd] = [i]

        return list(ana.values())

        