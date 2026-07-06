# This is a sample Python script.
import Task

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def main():

    while True:

        choice = input()

        if choice == 'N':
            newTask = Task
            newTask.title = input("Task: ")
            newTask.dueDate = input("Due Date (DD/MM/YYYY): ")
            # Add to Task manager

        elif choice == 'L':

            # List all tasks

        elif choice == 'Q':
            break

        else:
            print("Invalid Input")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

