from repositories import TaskRepository
from services import TaskService
from ui import ConsoleUI


def main() -> None:
    repository = TaskRepository()
    service = TaskService(repository)
    ui = ConsoleUI(service)

    ui.run()


if __name__ == "__main__":
    main()
