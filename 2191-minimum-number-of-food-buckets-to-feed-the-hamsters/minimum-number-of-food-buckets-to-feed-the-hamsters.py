class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if "HHH" in hamsters or hamsters.startswith("HH") or hamsters.endswith("HH") or hamsters == "H":
            return -1
        return hamsters.count("H") - hamsters.count("H.H")