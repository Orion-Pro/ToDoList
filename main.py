# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.

from Task import Bread
from pathlib import Path
import datetime


cwd = Path('task_list.txt')


#For now, overwrites each time. (parse or store a counter)
def write_to_file(task_list):
    for Task in task_list:
        to_write = str(Task.to_string()) + ", "
        cwd.write_text(to_write)

def read_from_file():
    content = cwd.read_text()
    content.strip(",")
    print(content)

def list_overdue(task_list):
    today = datetime.datetime.today()
    for task in task_list:
        if task.dueDate.year > today.year or task.dueDate.month > today.month or task.dueDate.day > today.day:
          print(f"{task.title}")
        else:
            continue




def main():

    task_list = []

    while True:

        newTask = Bread("", "")
        choice = input()

        if choice == 'N':
            newTaskTitle = input("Task: ")
            newTask.title=newTaskTitle
            date = input("Due Date (YYYY-MM-DD): ")
            dates = date.split('-')

            #casting to work on the datetime constructor
            year = int(dates[0])
            month = int(dates[1])
            day = int(dates[2])

            newTaskDueDate = datetime.datetime(year, month, day)
            newTask.dueDate = newTaskDueDate
            task_list.append(newTask)

        elif choice == 'L':
            counter = 0
            for Task in task_list:
                counter += 1
                to_write = str(Task.to_string())
                print(f"Task {counter}: " + to_write)

        elif choice == 'R':
            read_from_file()

        elif choice == 'Q':
            write_to_file(task_list)
            break

        elif choice == 'O':
            list_overdue(task_list)

        else:
            print("Invalid Input")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

# Add feature to remove completed task