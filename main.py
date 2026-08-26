from task import task
from task_list import task_list
import datetime

# For now, overwrites each time. (parse or store a counter)
# Cannot store more than once. Overwrites line everytime I add a new task.

# def mark_complete(task_list):
#     target = int(input("Complete Task #")) - 1
#     task_list.remove(task_list[target])
#     to_remove.append(task_list[target])

# def remove_completed(task_list):
#     for task in to_remove:
#         with open(cwd, '')


def main():
    to_do_list = task_list(0, [], 'task_list.txt')
    to_do_list.sync_list()

    while True:
        choice = input()

        if choice == 'N':
            newTask = task("", "")
            newTaskTitle = input("Task: ")
            newTask.title = newTaskTitle

            date = input("Due Date (DD/MM/YYYY): ")
            dates = date.split('/')

            #casting to work on the datetime constructor
            day = int(dates[0])
            month = int(dates[1])
            year = int(dates[2])

            newTask.dueDate = datetime.date(year, month, day)
            to_do_list.list.append(newTask)

        elif choice == 'L':
            counter = 0
            for task in to_do_list.list:
                counter += 1
                to_write = str(task.to_string())
                print(f"Task {counter}: " + to_write)

        elif choice == 'P':
            to_do_list.print_from_file()

        elif choice == 'Q':
            to_do_list.write_to_file()

        elif choice == 'O':
            to_do_list.list_overdue()

        # elif choice == 'R':
        #     mark_complete(task_list)

        else:
            print("Invalid Input")


if __name__ == '__main__':
    main()

# Fix read/write to file (avoid duplicacy and redundancy)
