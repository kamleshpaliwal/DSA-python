class Solution:
    def intersection(self, arr1: list, arr2: list) -> list:
        m = len(arr1)
        n = len(arr2)
        i, j = 0, 0
        result = []
        print("mmmmmm", m, n)
        while i < m and j < n:
            print("arr[i]", arr1[i], arr2[j])
            if arr1[i] < arr2[j]:
                i += 1
            elif arr1[i] > arr2[j]:
                j += 1
            else:
                result.append(arr1[i])

                k = i
                while i < m and arr1[i] == arr1[k]:
                    i += 1

                k = j
                while j < n and arr2[j] == arr2[k]:
                    j += 1

        return result


if __name__ == "__main__":
    arr1 = [1, 2, 2, 4]
    arr2 = [2, 4, 5]
    solution = Solution()
    result = solution.intersection(arr1, arr2)
    print("result", result)
