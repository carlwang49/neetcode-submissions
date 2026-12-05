class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # window = []
        # max_len = 0
        # for c in s:
        #     if c in window:
        #         # 有重複的
        #         # 把重複的下一個當作開頭, 重新算最長的 sequence
        #         idx = window.index(c)
        #         window = window[idx+1:]
        #     window.append(c)
        #     max_len = max(max_len, len(window))
            
        # return max_len
        last_appear_char = {} # 記錄每個字母上一次出現的位置
        l_idx = 0
        max_len = 0

        for r_idx, char in enumerate(s):
            if char in last_appear_char and last_appear_char[char] >= l_idx:
                l_idx = last_appear_char[char] + 1
            last_appear_char[char] = r_idx
            max_len = max(max_len, r_idx - l_idx + 1)
        
        return max_len