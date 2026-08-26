

class Bread:
    def __init__(self, title, dueDate):
        self.title = title
        self.dueDate = dueDate

    # def getTitle(self):
    #     return self.title
    #
    # def getDueDate(self):
    #     return self.getDueDate()

    def to_string(self):
        return f"{self.title} \tDue: {self.dueDate.day}-{self.dueDate.month}-{self.dueDate.year}"
