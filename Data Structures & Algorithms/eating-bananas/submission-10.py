class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles) ##1, 2
        mid = -1

        while lo < hi:
            mid = lo + (hi - lo) // 2

            if self.__can_eat_in_h__(piles, h, mid):
                hi = mid
            else:
                lo = mid + 1
        
        return max(hi, lo)

    
    def __can_eat_in_h__(self, piles: List[int], h: int, k: int) -> bool:
        hrs = 0

        for pile in piles:
            hrs += math.ceil(pile / k)
            
        
        return hrs <= h
        