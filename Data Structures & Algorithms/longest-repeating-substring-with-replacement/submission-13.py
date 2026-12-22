class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dic = dict()
        left = 0
        right = 0
        result = 0
 # ABC WITH k= 1  A:1, B:1, 
        while right < len(s):
            
            if s[right] not in dic:
                dic[s[right]] = 1
            else:
                dic[s[right]] += 1

            if ((right - left) >= k + max(dic.values())):     
                dic[s[left]] -= 1
                left += 1
                right += 1
                    # print(dic)
                continue

            result = max(result, right - left + 1)

            right += 1
        return result
