class task:
    def __init__(self, title, due_date):
        self.title = title
        self.due_date = due_date

    def get_title(self) -> str:
        return self.title
    
    def get_due_date(self) -> str:
        return self.due_date

    def to_string(self):
        return f"{self.title} \tDue: {self.due_date.day}-{self.due_date.month}-{self.due_date.year}"
