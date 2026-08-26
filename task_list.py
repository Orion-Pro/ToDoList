import datetime
from task import task

class task_list:
    def __init__(self, entry_count, list, file_path):
        self.entrycount = entry_count
        self.list = list
        self.file_path = file_path

    def write_to_file(self, offset):
        file = open(self.file_path, 'a')
        file_counter_addition = 0
        for item in self.list[offset:len(self.list)]:
            to_write = ""
            to_write = to_write + item.title + ";" + item.due_date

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
        file = open(self.file_path, 'r')
        to_read = file.readlines()
        for line in to_read:
            line.replace(';', ' ')

        return to_read

    def list_overdue(self):
        today = datetime.datetime.today()
        for task in self.list:
            if task.due_date.year < today.year or task.due_date.month < today.month or task.due_date.day < today.day:
                print(task.title)
                # print(f"{task.title}")
            else:
                continue

    def sync_list(self):
        new_list = []
        new_list = new_list + self.list + self.read_from_file()
        self.list = new_list
    
    def mark_complete(self):
        target = int(input("Complete Task #")) - 1
        self.list.remove(self.list[target])