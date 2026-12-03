class Solution:
    def pattern_search(self, text: str, pattern: str) -> list:
        m, n = len(pattern), len(text)
        i = 0
        result = []
        print("mmmm", m, n)
        while i <= (n - m):
            print("i----", i)
            for j in range(m):
                print("j---", j)
                if text[i + j] != pattern[j]:
                    break

            print("j--m", j, m)
            if j + 1 == m:
                result.append(i)

            if j == 0:
                i = i + 1
            else:
                i = i + j

        return result


if __name__ == "__main__":
    text = "ABCDABCBCABC"
    pattern = "BC"
    solution = Solution()
    result = solution.pattern_search(text, pattern)
    print("result", result)
