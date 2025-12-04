from utils import add_task, get_tasks

def show_menu():
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

def main():
    print("Welcome to To-Do App!")
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter a new task: ")
            print(add_task(task))

        elif choice == "2":
            print("Your tasks:")
            for i, task in enumerate(get_tasks(), start=1):
                print(f"{i}. {task}")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()
