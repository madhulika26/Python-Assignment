class student:
    def __init__(self,student_id,student_name):
        self._student_id =student_id
        self._student_name=student_name
    def get_student_details(self):
        return(self._student_id,self._student_name)
class marks(student):
    def __init__(self,student_id,student_name,marks):
        student.__init__(self,student_id,student_name)
        self._marks=marks
    def calculate_total(self):
        total=0
        for subject in self._marks:
            total=total+self._marks[subject]
        return total
            
