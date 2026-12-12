class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = {}
        for letter in s:
            # if letter in seen:
            #     seen[letter] += 1
            # else:
            #     seen[letter] = 1
            seen[letter] = seen.get(letter, 0) + 1

        for letter in t:
            # if letter in seen:
            #     seen[letter] -= 1
            # else:
            #     return False
            if letter not in seen or seen[letter] == 0:
                return False
            else:
                seen[letter] -= 1
                
        for count in seen.values():
            if count != 0:
                return False
        return True