
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        ct = Counter(students)

        for i in range(len(sandwiches)):
            top = sandwiches[i]
            if ct[top] <= 0:
                return len(sandwiches) - i
            else:
                ct[top] -= 1
        
        return 0





        