from abc import *
class CollegeAutomation(ABC):
    @abstractmethod
    def get_student_attendance(self):
        pass
    @abstractmethod
    def update_student_attendance(self):
        pass
    @abstractmethod
    def marks(self):
        pass
    @abstractmethod
    def update_marks(self):
        pass
    @abstractmethod
    def student_fee_info(self):
        pass
    @abstractmethod
    def update_student_fee_info(self):
        pass
