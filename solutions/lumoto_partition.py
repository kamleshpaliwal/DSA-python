class Solution:
    def lumoto_partition(self, arr: list, l: int, h: int) -> int:
        pivot = arr[h]
        i = l - 1
        for j in range(l, h):
            if arr[j] < pivot:
                i = i + 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[h] = arr[h], arr[i + 1]
        print("arr", arr)

        return i + 1


if __name__ == "__main__":
    arr = [10, 80, 30, 90, 50, 70]
    solution = Solution()
    result = solution.lumoto_partition(arr, 0, len(arr) - 1)
