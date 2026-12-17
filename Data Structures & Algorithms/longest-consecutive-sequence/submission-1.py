class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sett = set()
        currseq = 0
        maxseq = 0
        for elem in nums:
            sett.add(elem)
        for elem in sett:
            if elem - 1 not in sett:
                curr = elem
                while curr in sett:
                    currseq += 1
                    curr += 1

                maxseq = max(maxseq, currseq)
                currseq = 0
        return maxseq


             

