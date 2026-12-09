class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = defaultdict(lambda: set())
        for u, v in mappings:
            mp[u].add(v)
        l = len(s)
        l2 = len(sub)
        for i in range(l - l2 + 1):
            match = True
            for j in range(l2):
                c = s[i + j]
                if c != sub[j] and c not in mp[sub[j]]:
                    match = False
                    break
            if match:
                return True

        return False
