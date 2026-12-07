class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        '''
        n = len(hamsters)
        buckets = 0
        i = 0
        while i < n:
            if hamsters[i] != 'H':
                i += 1
                continue
            if i + 1 < n and hamsters[i + 1] == '.':
                buckets += 1
                i += 2
            elif i > 0 and hamsters[i - 1] == '.':
                buckets += 1
            else:
                return -1
            i += 1

        return buckets
        '''

        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )