class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """
        a = []
        b = 0
        c = 0
        for i in range(len(nums)):
            if b == 0:
                c = nums[i]
                b = 1
            if i == len(nums) - 1 or nums[i] != nums[i + 1] - 1:
                b = 0
                if c == nums[i]:
                    a.append(str(c))
                else:
                    a.append(str(c) + "->" + str(nums[i]))

        return a


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna