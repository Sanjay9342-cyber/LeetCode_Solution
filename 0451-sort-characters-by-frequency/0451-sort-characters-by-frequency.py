class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        for i in s:
            freq[i]=freq.get(i,0) + 1
        freq=sorted(freq.items(), key=lambda x: -x[1])
        return "".join([key*value for key,value in freq])