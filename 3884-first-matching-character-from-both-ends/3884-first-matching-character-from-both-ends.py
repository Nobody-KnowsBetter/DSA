class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # a = set(s)
        l = len(s)
        # if len(a) == l:
        #     return -1
        # else:
        for i in range((l+1)//2):
            if s[i] == s[l - i - 1]:
                return i
        return -1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna