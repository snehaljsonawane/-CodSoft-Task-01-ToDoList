#tasks = []
#
#def show_tasks():
#    print("\nYour Tasks:")
#    for i, task in enumerate(tasks, 1):
#        print(f"{i}. {task}")

#while True:
#    print("\nOptions: add / view / delete / exit")
#    choice = input("Choose: ").lower()
#
#    if choice == "add":
#        task = input("Enter task: ")
#        tasks.append(task)
#    elif choice == "view":
#        show_tasks()
#    elif choice == "delete":
#            show_tasks()
#num = int(input("Task number to delete: "))
#        if 0 < num <= len(tasks):
#            tasks.pop(num - 1)
#    elif choice == "exit":
#        break
#    else:
#        print("Invalid choice.")
