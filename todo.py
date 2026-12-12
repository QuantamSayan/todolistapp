CHOICES = {
    1: "View todo list",
    2: "Mark task done",
    3: "Add task",
    4: "View completed tasks",
    5: "Exit"
}

def fetchTodo() -> tuple[dict, int]:
    with open("todo.txt", "r") as f:
        todo_data = f.read()
        if todo_data == "" : return {}, 0
        todo_dict = { x.split(":")[0]:x.split(":")[1] for x in todo_data.split(",")}
        TASK_SERIAL = int(todo_data.split(",")[-1].split(":")[0].split()[-1])
        return todo_dict,TASK_SERIAL

def markDone(todo_dict: dict, task_done: str):
    try:
        if task_done in todo_dict:
            if "(COMPLETED)" not in todo_dict[task_done]:
                todo_completed_dict = fatchCompletedTodo()
                todo_completed_dict[task_done] = todo_dict[task_done]
                with open("todo_completed.txt", "w") as fc:
                    s = ",".join(
                        f"{taks_no}:{task_description}" for taks_no, task_description in todo_completed_dict.items()
                    )
                    fc.write(s)
                todo_dict[task_done]+="(COMPLETED)"
            else:
                raise Exception("Task already completed")
        else:
            raise Exception("Task not registered")
    except Exception as e:
        print(e)

def addTask(todo_dict: dict, task_description: str, TASK_SERIAL: int):
    todo_dict[f"Task {TASK_SERIAL}"] = task_description

def editTodo(todo_dict: dict):
    with open("todo.txt", "w") as f:
        s = ",".join(
            f"{task_no}:{task_description}"
            for task_no, task_description in todo_dict.items()
        )
        f.write(s)

def fatchCompletedTodo() -> dict:
    with open("todo_completed.txt", "r") as fc:
        todo_completed_data = fc.read()
        if todo_completed_data == "": return {}
        dict = { x.split(":")[0]:x.split(":")[1] for x in todo_completed_data.split(",")}
        return dict

def main():
    print("Welcome to Todo Application!")
    while True:
        while True:
            try:
                for choice_no, choice_description in CHOICES.items():
                    print(f"{choice_no}:{choice_description}")
                choice = int(input("Enter choice: "))
                if choice not in CHOICES:
                    raise ValueError("Enter choice from given options")
                break
            except ValueError as e:
                print(e)

        match choice:
            case 1:
                todo_dict,TASK_SERIAL = fetchTodo()
                print("===========================================")
                if todo_dict == {} :
                    print("Empty Todo list!")
                    print("===========================================")
                    continue
                for task_no, task_description in todo_dict.items():
                    print(f"{task_no}: {task_description}")
                print("===========================================")
                editTodo(todo_dict)
            case 2:
                todo_dict,TASK_SERIAL = fetchTodo()
                if todo_dict == {} :
                    print("NO tasks in Todo list in the first place!")
                    continue
                task_done = input("Enter task done (enter \"Task 5\" if 5th task is done): ")
                markDone(todo_dict, task_done)
                editTodo(todo_dict)
            case 3:
                todo_dict,TASK_SERIAL = fetchTodo()
                task_description = input("Enter the description of task: ").strip()
                TASK_SERIAL+=1
                addTask(todo_dict, task_description, TASK_SERIAL)
                editTodo(todo_dict)
            case 4:
                todo_completed_dict = fatchCompletedTodo()
                print("===========================================")
                if todo_completed_dict == {}:
                    print("No tasks completed!")
                    print("===========================================")
                    continue
                for task_no, task_description in todo_completed_dict.items():
                    print(f"{task_no}:{task_description}")
                print("===========================================")
            case 5:
                break
            case _:
                print("Wrong choice!")

if __name__ == "__main__":
    main()