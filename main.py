import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        tasks = json.load(file)
        # Ensure backward compatibility - add priority if missing
        for task in tasks:
            if "priority" not in task:
                task["priority"] = "medium"
        return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks, description):
    priority = input("Enter priority (low/medium/high) [default: medium]: ").strip().lower()
    if priority not in ["low", "medium", "high"]:
        priority = "medium"
    
    task = {
        "description": description,
        "completed": False,
        "priority": priority
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task saved successfully")




def list_tasks(tasks):
    if len(tasks) == 0:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):
        status = "Done" if task["completed"] else "Not Done"
        priority = task.get("priority", "medium")  # Default to medium for backward compatibility
        print(f"{i+1}. {task['description']} [{status}] - Priority: {priority}")

def complete_task(tasks, index):
    if index < 0 or index >= len(tasks):
        print("Invalid task number")
        return
    tasks[index]["completed"] = True
    save_tasks(tasks)
    print("Task marked as complete")

def delete_task(tasks, index):
    if index < 0 or index >= len(tasks):
        print("Invalid task number")
        return
    tasks.pop(index)
    save_tasks(tasks)
    print("Task deleted")

def count_tasks(tasks):
    total = len(tasks)
    print(f"Total tasks: {total}")

def main():
    tasks = load_tasks()

    while True:
        command = input("\nEnter command (add/list/complete/delete/count/exit): ").strip().lower()

        if command == "add":
            desc = input("Enter task description: ")
            add_task(tasks, desc)

        elif command == "list":
            list_tasks(tasks)

        elif command == "complete":
            num = int(input("Enter task number: ")) - 1
            complete_task(tasks, num)

        elif command == "delete":
            num = int(input("Enter task number: ")) - 1
            delete_task(tasks, num)

        elif command == "count":
            count_tasks(tasks)

        elif command == "exit":
            print("Goodbye")
            break

        else:
            print("Invalid command")

def test_program():
    """Test the task tracker functions"""
    print("\n" + "="*50)
    print("TESTING TASK TRACKER")
    print("="*50)
    
    # Test 1: Create test tasks
    print("\n--- Test 1: Adding Tasks ---")
    test_tasks = []
    add_task(test_tasks, "Buy groceries")
    add_task(test_tasks, "Complete project")
    add_task(test_tasks, "Exercise for 30 minutes")
    
    # Test 2: List tasks
    print("\n--- Test 2: Listing All Tasks ---")
    list_tasks(test_tasks)
    
    # Test 3: Complete a task
    print("\n--- Test 3: Completing Task 2 ---")
    complete_task(test_tasks, 1)
    list_tasks(test_tasks)
    
    # Test 4: Delete a task
    print("\n--- Test 4: Deleting Task 1 ---")
    delete_task(test_tasks, 0)
    list_tasks(test_tasks)
    
    # Test 5: Invalid operations
    print("\n--- Test 5: Testing Invalid Operations ---")
    print("Trying to complete task 10 (invalid):")
    complete_task(test_tasks, 9)
    print("Trying to delete task 15 (invalid):")
    delete_task(test_tasks, 14)
    
    print("\n" + "="*50)
    print("TESTS COMPLETED")
    print("="*50)

if __name__ == "__main__":
    # Uncomment the line below to run tests
    # test_program()
    
    # Comment out the line below to disable interactive mode
    main()




