from idlelib.pyshell import eof

from Task import Bread
import datetime


cwd = "task_list.txt"
file = open(cwd)
file_counter = 0

#For now, overwrites each time. (parse or store a counter)
#Cannot store more than once. Overwrites line everytime I add a new task.
def write_to_file(task_list):
    file = open(cwd, 'a')
    for Task in task_list:
        to_write = str(Task.to_string())
        file.write(to_write)

def print_from_file():
    file = open(cwd, 'r')
    for line in file:
        print(line)


def read_from_file():
    content = cwd.read_text()
    content.strip()
    print(content)

def list_overdue(task_list):
    today = datetime.datetime.today()
    for task in task_list:
        if task.dueDate.year < today.year or task.dueDate.month < today.month or task.dueDate.day < today.day:
          print(f"{task.title}")
        else:
            continue

def sync_list(task_list):
    file = open(cwd, 'r')
    to_print = file.readlines()
    if len(to_print) == 0:
        print(f"File is Empty.")
        return
    else:
        for line in to_print:
            print(line, end="")

def mark_complete(task_list):
    target = int(input("Complete Task #")) - 1
    task_list.remove(task_list[target])

def main():

    task_list = []
    sync_list(task_list)

    while True:

        newTask = Bread("", "")
        choice = input()

        if choice == 'N':
            newTaskTitle = input("Task: ")
            newTask.title=newTaskTitle
            date = input("Due Date (DD/MM/YYYY): ")
            dates = date.split('/')

            #casting to work on the datetime constructor
            day = int(dates[0])
            month = int(dates[1])
            year = int(dates[2])

            newTask.dueDate = datetime.date(year, month, day)
            task_list.append(newTask)

        elif choice == 'L':
            counter = 0
            for Task in task_list:
                counter += 1
                to_write = str(Task.to_string())
                print(f"Task {counter}: " + to_write)

        elif choice == 'P':
            print_from_file()

        elif choice == 'Q':
            write_to_file(task_list)
            break

        elif choice == 'O':
            list_overdue(task_list)

        elif choice == 'R':
            mark_complete(task_list)

        else:
            print("Invalid Input")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# Fix read/write to file (avoid duplicacy and redundancy)