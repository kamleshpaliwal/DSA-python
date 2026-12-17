class Solution:
    def merge_sort(self, arr: list, n: int) -> int:
        temp_arr = [0] * n
        return self._merge_sort(arr, temp_arr, 0, n - 1)

    def _merge_sort(self, arr: list, temp_arr: list, left: int, right: int) -> int:

        inv = 0

        if left < right:

            mid = (left + right) // 2

            inv += self._merge_sort(arr, temp_arr, left, mid)

            inv += self._merge_sort(arr, temp_arr, mid + 1, right)

            inv += self.merge(arr, temp_arr, left, mid, right)

        return inv

    def merge(self, arr: list, temp_arr: list, left: int, mid: int, right: int) -> int:
        i = left
        j = mid + 1
        k = left
        inv_count = 0

        while i <= mid and j <= right:

            if arr[i] <= arr[j]:
                temp_arr[k] = arr[i]
                i += 1
                k += 1
            else:
                temp_arr[k] = arr[j]
                j += 1
                k += 1
                inv_count += mid - i + 1

        while i <= mid:
            temp_arr[k] = arr[i]
            i += 1
            k += 1

        while j <= right:
            temp_arr[k] = arr[j]
            j += 1
            k += 1

        return inv_count


if __name__ == "__main__":
    arr = [1, 20, 6, 4, 5]
    n = len(arr)
    solution = Solution()
    result = solution.merge_sort(arr, n)
    print("result", result)
