class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)
        res = []

        for word in strs:
            sortedWord = "".join(sorted(word))
            hashMap[sortedWord].append(word)
        
        for item in hashMap:
            res.append(hashMap[item])

        return res