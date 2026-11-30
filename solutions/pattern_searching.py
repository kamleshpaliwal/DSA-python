class Solution:
    def find_pattern(self, text: str, pat: str) -> list:
        pos = text.find(pat)
        result = []
        while pos >= 0:
            result.append(pos)
            pos = text.find(pat, pos + 1)

        return result


if __name__ == "__main__":
    solution = Solution()
    text = "geeks for geeks"
    pattern = "for"
    result = solution.find_pattern(text, pattern)
    print("result", result)
