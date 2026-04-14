from services import TaskService


class ConsoleUI:
    def __init__(self, service: TaskService) -> None:
        self.service = service

    def run(self) -> None:
        while True:
            print("\n=== Task Manager ===")
            print("1. Add task")
            print("2. List tasks")
            print("3. Complete task")
            print("4. Exit")

            choice = input("Choose an option: ").strip()

            if choice == "1":
                self._add_task()
            elif choice == "2":
                self._list_tasks()
            elif choice == "3":
                self._complete_task()
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")

    def _add_task(self) -> None:
        title = input("Enter task title: ")

        try:
            task = self.service.create_task(title)
            print(f"Created: [{task.id}] {task.title}")
        except ValueError as e:
            print(f"Error: {e}")

    def _list_tasks(self) -> None:
        tasks = self.service.list_tasks()

        if not tasks:
            print("No tasks.")
            return

        for task in tasks:
            status = "DONE" if task.done else "TODO"
            print(f"[{task.id}] {task.title} - {status}")

    def _complete_task(self) -> None:
        raw = input("Enter task id: ")

        try:
            task_id = int(raw)
            task = self.service.complete_task(task_id)
            print(f"Completed: [{task.id}] {task.title}")
        except ValueError as e:
            print(f"Error: {e}")