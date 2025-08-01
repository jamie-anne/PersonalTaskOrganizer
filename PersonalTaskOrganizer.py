#Author: Jamie Anne Banjola
#Date: July 31, 2025
#Title: Just a simple task organizer for practice purposes.
#
#
ascii_art = '''
__  ____   __  _____ ___        ____   ___    _     ___ ____ _____ 
|  \/  \ \ / / |_   _/ _ \      |  _ \ / _ \  | |   |_ _/ ___|_   _|
| |\/| |\ V /    | || | | |_____| | | | | | | | |    | |\___ \ | |  
| |  | | | |     | || |_| |_____| |_| | |_| | | |___ | | ___) || |  
|_|  |_| |_|     |_| \___/      |____/ \___/  |_____|___|____/ |_|  
'''

print("\n" * 3)
print(ascii_art)

tasks = {}
while True: 
    print("____MENU________________________________")
    print(" [ 1 ] ADD TASK")
    print(" [ 2 ] MARK AS DONE")
    print(" [ 3 ] VIEW TASKS")
    print(" [ 4 ] DELETE TASK")
    print(" [ 5 ] SEARCH TASK")
    print(" [ 6 ] EXIT")
    choice = int(input("Enter a number: "))
    if choice == 1:
        print(" ")
        print("____ADD TASK__________________________")
        number_task = int(input("How many task do you want to input: "))
        i = 1
        while i <= number_task:
            add= input(f"Enter task name {i}: ")
            status = "Pending"
            tasks[add] = status
            i += 1
        print("Task successfully added!")
        print(" ")
    elif choice == 2:
        print(" ")
        print("____MARK AS DONE______________________")
        done = input("Enter task name: ")
        if done in tasks:
            status = "Done"
            tasks[done] = status
            print("Task updated!")
        else:
            print("Task not found. Try Again.")
            print(" ")

    elif choice == 3:
        print(" ")
        print("____VIEW TASKS________________________")
        if tasks:
            for task, status in tasks.items():
                print(f"- {task:<10}   : {status}")
        else:
            print("No tasks found.")
        print(" ")

    elif choice == 4:
        print(" ")
        print("____DELETE TASK______________________________")
        delete =  input("Enter task name: ")
        if delete in tasks:
            del tasks[delete]
            print("Successfully deleted.")
        else:
            print("Task not found. Try again.")
        print(" ")

    elif choice == 5:
        print(" ")
        print("____SEARCH TASK______________________________")
        search = input("Enter task name: ")
        if search in tasks:
            print(f"{search} : {tasks[search]}")
        else:
            print("Task not found.")
        print(" ")

    elif choice == 6:
        print(" ")
        print("____EXIT______________________________")
        exit()
    else:
        print("Invalid input. Try again.")

