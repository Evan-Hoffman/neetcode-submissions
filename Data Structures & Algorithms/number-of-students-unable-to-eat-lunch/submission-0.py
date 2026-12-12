from collections import deque

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        q = deque(students)
        cur = 0
        ct = 0

        while q and ct < len(q) and cur < len(sandwiches):
            if q[0] == sandwiches[cur]:
                q.popleft()
                cur += 1
                ct = 0
            else:
                student = q.popleft()
                ct += 1
                q.append(student)
        
        return len(q)




        