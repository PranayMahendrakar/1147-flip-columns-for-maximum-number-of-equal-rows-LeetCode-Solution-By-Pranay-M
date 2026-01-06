class Solution:
    def maxEqualRowsAfterFlips(self, matrix: List[List[int]]) -> int:
        # Two rows can be made equal if one is the complement of the other or same
        # Use pattern matching - normalize each row to start with 0
        # Time: O(m*n), Space: O(m*n)
        from collections import Counter
        
        patterns = Counter()
        
        for row in matrix:
            # Normalize: if row[0] is 1, flip all bits
            if row[0] == 1:
                pattern = tuple(1 - x for x in row)
            else:
                pattern = tuple(row)
            patterns[pattern] += 1
        
        return max(patterns.values())