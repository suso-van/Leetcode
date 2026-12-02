class Solution(object):
    def topKFrequent(self, nums, k):
        s = {}
        a = []
        for i in nums:
            if i not in s:
                s[i] = 1
            else:
                s[i] += 1
        
        a = sorted(s, key=s.get, reverse = True)
        return a[:k]
