import datetime

class task_list:
    def __init__(self, entry_count, list, file_path):
        self.entrycount = entry_count
        self.list = list
        self.file_path = file_path

    def write_to_file(self):
        file = open(self.file_path, 'a')
        file_counter_addition = 0
        for task in self.list:
            to_write = str(task.to_string())
            file.write(to_write)
            file_counter_addition = file_counter_addition + 1

        return file_counter_addition

    def print_from_file(self):
        file = open(self.file_path, 'r')
        to_print = file.readlines()
        file_counter = len(to_print)
        if file_counter == 0:
            print(f"File is Empty.")
            return
        for line in to_print:
            print(line)

    def read_from_file(self):
        to_read = self.file_path.read_lines()
        return to_read

    def list_overdue(self):
        today = datetime.datetime.today()
        for task in self.list:
            if task.dueDate.year < today.year or task.dueDate.month < today.month or task.dueDate.day < today.day:
                print(task.title)
                # print(f"{task.title}")
            else:
                continue

    def sync_list(self):
        new_list = []
        new_list = new_list + self.list + self.read_from_file()
        self.list = new_list

        # return self
    
    def mark_complete(self):
        target = int(input("Complete Task #")) - 1
        self.list.remove(self.list[target])