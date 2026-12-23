class Solution:
    def hoarse_partition(self, arr: list, l: int, h: int) -> int:
        i = l - 1
        j = h + 1
        pivot = arr[l]
        while True:
            i += 1
            while arr[i] < pivot:
                i += 1

            j -= 1
            while arr[j] > pivot:
                j -= 1

            if i >= j:
                return j

            arr[i], arr[j] = arr[j], arr[i]


if __name__ == "__main__":
    solution = Solution()
    arr = [5, 3, 8, 4, 2, 7, 1, 10]
    result = solution.hoarse_partition(arr, 0, len(arr) - 1)
    print("result", result)
