class Solution:
    def union_of_two_sorted_arrays(self, nums1: list, nums2: list) -> list:
        m, n = len(nums1), len(nums2)
        i, j = 0, 0
        result = []

        while i < m and j < n:
            if i > 0 and nums1[i] == nums1[i - 1]:
                i += 1
            elif j > 0 and nums2[j] == nums2[j - 1]:
                j += 1
            elif nums1[i] < nums2[j]:
                result.append(nums1[i])
                i += 1
            elif nums1[i] > nums2[j]:
                result.append(nums2[j])
                j += 1
            elif nums1[i] == nums2[j]:
                result.append(nums1[i])

        while i < m and nums1[i] != nums1[i - 1]:
            result.append(nums1[i])
            i += 1

        while j < n and nums2[j] != nums2[j - 1]:
            result.append(nums2[j])
            j += 1

        return result


if __name__ == "__main__":
    solution = Solution()
    nums1 = [1, 2, 2, 8]
    nums2 = [3, 4, 4, 4, 6]
    result = solution.union_of_two_sorted_arrays(nums1, nums2)
    print("result", result)
