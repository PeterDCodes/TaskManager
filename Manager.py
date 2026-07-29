
#Task manager repsonisble for starting stopping creating and cleaning up tasks in the event loop
import asyncio
from ManagedTask import ManagedTask


class Manager:
    def __init__(self, name: str = "UnnamedTaskManager"):
        self.name = name
        self.pending_tasks: asyncio.Queue[str] = asyncio.Queue()
        self.tasks: dict[str, ManagedTask] = {}
        self.task_counter = 0

    def __str__(self):
        return f"{self.name} - Active Tasks: {list(self.active_task_names())}"


    def getStatus(self):
        "Returns JSON on status metrics"
        pass    

    def add_task(self, task: ManagedTask):
        """
        Register a ManagedTask and enqueue it to start. If a task with the
        same name exists and is still running, it will be kept.
        """
        existing = self.tasks.get(task.name)
        if existing and existing.is_running():
            print(f"Task {task.name} already running; ignoring new request")
            return

        self.tasks[task.name] = task
        self.pending_tasks.put_nowait(task.name)

    def active_task_names(self):
        for name, task in self.tasks.items():
            if task.is_running():
                yield name

    def get_status(self):
        if any(task.is_running() for task in self.tasks.values()):
            for task in self.tasks.values():
                if task.is_running():
                    print(f"Task status: {task}")
        else:
            print("No active tasks")

    async def status_loop(self):
        while True:
            self.get_status()
            await asyncio.sleep(5)

    async def manage_tasks(self):
        while True:
            task_name = await self.pending_tasks.get()
            task = self.tasks.get(task_name)
            if not task:
                continue

            if task.is_running():
                print(f"Task {task.name} is already running")
                continue

            print(f"Starting new task: {task.name}")
            task.start()

    async def start_listener(self):
        while True:
            print("Getting Instruction")
            task = await self.get_input()
            if task:
                self.add_task(task)

    async def get_input(self):
        """
        Fake simulation of receiving a task object to do.
        """
        await asyncio.sleep(3)
        self.task_counter += 1
        return ManagedTask(task=forever_loop, name=f"Task{self.task_counter}")

    async def stop_task(self, name: str):
        task = self.tasks.get(name)
        if not task:
            print(f"Task {name} not found")
            return

        await task.stop()
        print(f"Stopped task: {name}")

    async def start_manager(self):
        print("Starting Manager")

        listener = asyncio.create_task(self.start_listener())
        manager = asyncio.create_task(self.manage_tasks())
        status = asyncio.create_task(self.status_loop())
        canceller = asyncio.create_task(task_canceller(self))

        await asyncio.gather(listener, manager, status, canceller)


async def task_canceller(manager: Manager):
    await asyncio.sleep(10)
    for name in list(manager.active_task_names()):
        await manager.stop_task(name)


async def forever_loop():
    try:
        while True:
            print("fake task")
            await asyncio.sleep(1)
    except asyncio.CancelledError:
        print("cleanup forever_loop")
        raise
