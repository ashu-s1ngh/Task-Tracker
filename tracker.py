from datetime import datetime
import json

# load tasks
def loadTasks():
    try:
        with open("tasks.json", "r") as f:
            data = json.load(f)
        return data if data else []

    except (FileNotFoundError, json.JSONDecodeError):
        return []





# save tasks
def saveTasks(data):
    with open("tasks.json", "w") as f:
        json.dump(data, f, indent=5)



# find task by id
def find_task_by_id(data, task_id):
    return next((t for t in data if t["TaskId"] == task_id), None)




# new task
def newTask():
    input_task = input("Enter the task name or q to quit: ").strip()
    if input_task.lower() == "q":
        return "q"
    
    data = loadTasks()
    last_id = data[-1]["TaskId"] if data else 0

    task = {
                "TaskId" : last_id + 1,
                "Description" : input_task,
                "Status" : "PENDING",
                "CreatedAt" : str(datetime.now()),
                "UpdatedAt" : str(datetime.now())
            }
    
    data.append(task)
    saveTasks(data)
    print("Task Registered Successfully")
    
        





# update task
def updateTask():
    raw_id = input("Enter the task ID you would like to update or q to quit: ").strip()
    if raw_id.lower() == "q":
        return "q"
    
    try:
        task_id = int(raw_id)
    except:
        print("Invalid input, enter a number")
        return

    data = loadTasks()

    if not data:
        print("No tasks to update")
        return
    
    task = find_task_by_id(data, task_id)


    if task == None:
        print("No task found")
        return
    else:
        desired_update = input("What would you like to update? Description(d)/Status(s)/Quit(q): ").strip().lower()

        if desired_update == "q":
            return "q"
        elif desired_update == "d":
            updated_description = input("Enter the new description: ").strip()
            task["Description"] = updated_description
            task["UpdatedAt"] = str(datetime.now())
            saveTasks(data)
            print("Description updated successfuly")
        elif desired_update == "s":
            print("Status options: DONE / PENDING / IN PROGRESS")
            new_status = input("Enter the new status: ").strip().upper()
            if new_status in ["DONE", "PENDING" ,"IN PROGRESS"]:
                task["Status"] = new_status
                task["UpdatedAt"] = str(datetime.now())
                saveTasks(data)
                print("Status updated successfuly")
            else:
                print("Invalid Input")
                return
        





# list all task
def listAll():
    data = loadTasks()
    print("No tasks found") if data==[] else print(json.dumps(data, indent=5))
    





# list by status
def listByStatus():
    data = loadTasks()
    if data == []:
        print("No tasks found")
        return
    
    filter_by = input("Filter tasks by status or enter q to quit( DONE / PENDING / IN PROGRESS): ").strip()
    status = filter_by.upper()

    if filter_by.lower() == "q":
        return "q"
    elif status in ["DONE", "PENDING", "IN PROGRESS"]:
        tasks = [t for t in data if t["Status"] == status]
        print(f"No {status} tasks found") if tasks == [] else print(json.dumps(tasks, indent=5))
        return



# list by id
def listByID():
    data = loadTasks()
    if data == []:
        print("No tasks found")
        return
    
    raw_id = input("Enter the task ID or q to quit: ").strip()
    if raw_id.lower() == "q":
        return "q"
    
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID, please enter a number")
        return
    
    
    task = find_task_by_id(data=data, task_id=task_id)

    if task is None:
        print("Task not found")
        return
    print(json.dumps(task, indent=5))
    return






# delete all
def deleteAll():
    confirm = input("Are you sure you want to delete all tasks?(y/n): ").lower()

    if confirm == "y":
        with open("tasks.json", "w") as f:
            json.dump([], f)
        print("All tasks deleted successfully")
        return
    else:
        print("Cancelled.")
        return





# delete by status
def deleteByStatus():
    data = loadTasks()
    if data == []:
        print("No tasks found")
        return
    
    filter_by = input("Delete tasks by status or enter q to quit( DONE / PENDING / IN PROGRESS): ").strip()
    status = filter_by.upper()

    if filter_by.lower() == "q":
        return "q"
    elif status in ["DONE", "PENDING", "IN PROGRESS"]:
        confirm = input("Are you sure you want to delete all tasks?(y/n): ").lower()
        if confirm == "y":
            tasks = [t for t in data if t["Status"] != status]
            saveTasks(tasks)
            print(f"All {status} tasks deleted successfully")
            return
        else:
            print("Cancelled.")
            return



# delete by id
def deleteById():
    data = loadTasks()
    if data == []:
        print("No tasks to delete")
        return
    
    raw_id = input("Enter the task ID or q to quit: ").strip()
    if raw_id.lower() == "q":
        return "q"
    
    try:
        task_id = int(raw_id)
    except ValueError:
        print("Invalid ID, please enter a number")
        return
    
    
    confirm = input(f"Are you sure you want to delete task {task_id}?(y/n): ").lower()
    if confirm == "y":
        tasks = [t for t in data if t["TaskId"] != task_id]
        saveTasks(tasks)
        print(f"Task {task_id} deleted successfully")
        return
    else:
        print("Cancelled.")
        return
    



# main
def main():
    print("Welcome to the task manager")
    while True:
        print("New Task(n) / Update Task(u) / List Tasks(l) / Delete Tasks(d) / Quit(q)")
        main_input = input("Choose from the options above: ").strip().lower()
        
        if main_input == "q":
            print("GoodBye!")
            break
        elif main_input == "n":
            result = newTask()
            if result == "q":
                print("GoodBye!")
                break
        elif main_input == "u":
            result = updateTask()
            if result == "q":
                print("GoodBye!")
                break
        elif main_input == "l":
            list_preference = input("What tasks would you like to list? All(a) / By Status(s) / By ID(id) / Quit(q): ").strip().lower()
            if list_preference == "q":
                print("GoodBye!")
                break

            if list_preference == "a":
                result = listAll()
                if result == "q":
                    print("GoodBye!")
                    break

            if list_preference == "s":
                result = listByStatus()
                if result == "q":
                    print("GoodBye!")
                    break

            if list_preference == "id":
                result = listByID()
                if result == "q":
                    print("GoodBye!")
                    break
        elif main_input == "d":
            delete_preference = input("What tasks would you like to delete? All(a) / By Status(s) / By ID(id) / Quit(q): ").strip().lower()
            if delete_preference == "q":
                print("GoodBye!")
                break

            if delete_preference == "a":
                result = deleteAll()
                if result == "q":
                    print("GoodBye!")
                    break

            if delete_preference == "s":
                result = deleteByStatus()
                if result == "q":
                    print("GoodBye!")
                    break

            if delete_preference == "id":
                result = deleteById()
                if result == "q":
                    print("GoodBye!")
                    break
            
        else:
            print("Invalid Input")

            



# call

if __name__ == "__main__":
    main()