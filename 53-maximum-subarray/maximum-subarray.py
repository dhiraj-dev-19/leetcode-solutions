class Solution:
    def maxSubArray(self, nums):

        # Initialize maximum with first element
        maxi = nums[0]

        # Initialize running sum
        sum_val = 0

        # Traverse the array
        for num in nums:

            # Add current element to sum
            sum_val += num

            # Update maximum subarray sum
            maxi = max(maxi, sum_val)

            # If sum becomes negative, reset it
            if sum_val < 0:
                sum_val = 0

        # Return final answer
        return maxi
if __name__ == "__main__":
    sol = Solution()

    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

    print(sol.maxSubArray(nums))