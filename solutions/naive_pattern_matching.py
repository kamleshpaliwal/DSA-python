class Solution:
    def pattern_naive_match(self, text: str, pattern: str) -> list:
        n = len(text)
        m = len(pattern)
        result = []

        for i in range(n - m + 1):
            print("i-----", i)
            j = 0
            while j < m:
                print("i", text[j + i], pattern[j])
                if text[j + i] != pattern[j]:
                    break
                j += 1

            print("j", j, m)
            if j == m:
                result.append(i)

        return result


if __name__ == "__main__":
    text = "ABCABCDABC"
    pattern = "ABC"
    solution = Solution()
    result = solution.pattern_naive_match(text, pattern)
    print(result)
