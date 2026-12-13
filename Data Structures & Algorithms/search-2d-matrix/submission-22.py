class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo, hi = 0, len(matrix) - 1

        while lo <= hi:
            mid = lo + (hi - lo) // 2

            if matrix[mid][0] <= target and (mid == len(matrix) - 1 or matrix[mid + 1][0] > target):
                break

            elif matrix[mid][0] > target:
                hi = mid - 1
            
            else:
                lo = mid + 1
        
        if lo <= hi:
            left, right = 0, len(matrix[mid]) - 1

            while left <= right:
                m = left + (right - left) // 2

                if target > matrix[mid][m]:
                    left = m + 1
                elif target < matrix[mid][m]:
                    right = m - 1
                else:
                    return True

            return False

        return False
