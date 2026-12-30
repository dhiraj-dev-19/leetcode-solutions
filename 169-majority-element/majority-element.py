from typing import List

# Solution class containing the majorityElement method
class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        lead = 0
        majority = -1
# Phase 1: Find potential majority element
        for idx in range(0, n):
            if nums[idx] == majority:
                lead += 1
            elif lead == 0:
                    majority = nums[idx]
                    lead = 1
            else: lead -= 1

        # Phase 2: Verify the majority element
        count = 0
        for idx in range(n):
            if nums[idx] == majority:
                count += 1

        # Return majority element if it occurs more than n/2 times
        if count > n // 2:
            return majority
        else:
            return -1  # No majority element found
# Run the logic directly
if __name__ == "__main__":
    # Hardcoded test input
    nums = [2, 2, 1, 1, 2, 2, 2]

    # Create object and call method
    sol = Solution()
    result = sol.majorityElement(nums)

    # Print result
    if result != -1:
        print("Majority element is:", result)
    else:
        print("No majority element found.")