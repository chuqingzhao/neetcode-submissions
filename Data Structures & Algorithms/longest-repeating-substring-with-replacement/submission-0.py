class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_dict = {}
        left = 0
        right = 0
        max_len = 0

        for right in range(len(s)):
            char_dict[s[right]] = char_dict.get(s[right], 0) + 1

            sub_count = (right-left+1)-max(char_dict.values())
            while sub_count > k:
                char_dict[s[left]] = char_dict[s[left]] - 1
                left += 1
                sub_count = (right-left+1)-max(char_dict.values())

            max_len = max(max_len, right-left+1)

        return max_len