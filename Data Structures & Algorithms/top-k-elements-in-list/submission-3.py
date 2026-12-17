class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        freq = [[] for _ in range(len(nums) + 1)]
        result = []
        for elem in nums:
            seen[elem] = seen.get(elem, 0) + 1
        for elem in seen:
            count = seen[elem]
            freq[count].append(elem)
        curr = len(nums)
        while k > 0:
            if freq[curr] != []:
                length = len(freq[curr])
                result.extend(freq[curr])
                k -= length
            curr -=1   

        return result
