from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.mapStruct = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mapStruct[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        timeline = self.mapStruct[key]

        lo, hi = 0, len(timeline) - 1

        while lo <= hi:
            mid = lo + (hi - lo) // 2

            if timeline[mid][0] == timestamp or (timeline[mid][0] < timestamp and ((mid < len(timeline) - 1 and timeline[mid + 1][0] > timestamp) or mid == len(timeline) - 1)):
                return timeline[mid][1]
            
            elif timeline[mid][0] < timestamp:
                lo = mid + 1
            
            else:
                hi = mid - 1
        
        return ""
        
