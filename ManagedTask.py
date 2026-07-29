
"""
Task object is used to build a coroutine that is given to the manager for handling.
"""
from datetime import datetime
import asyncio
from typing import Awaitable, Callable, Optional


class ManagedTask:
    def __init__(self, task: Callable[[], Awaitable] | Awaitable, name: str):
        """
        task: coroutine function or coroutine object to run when started.
        name: identifier for the task within the manager.
        """
        self.name = name
        self._task_factory = task if callable(task) else lambda: task
        self._task: Optional[asyncio.Task] = None
        self.dt_created = datetime.now()

    def start(self) -> asyncio.Task:
        """
        Schedule the task on the event loop if it is not already running.
        Returns the asyncio.Task instance.
        """
        if self._task and not self._task.done():
            return self._task

        coro = self._task_factory()
        self._task = asyncio.create_task(self._run(coro), name=self.name)
        print(f"Starting Task: {self.name}")
        return self._task

    async def _run(self, coro: Awaitable):
        try:
            await coro
        except asyncio.CancelledError:
            # Allow cleanup inside the coroutine, then bubble up cancellation.
            print(f"Task {self.name} cancelled")
            raise

    async def stop(self):
        """
        Cancel the running task and wait for it to finish cleanup.
        """
        if not self._task or self._task.done():
            return

        self._task.cancel()
        try:
            await self._task
        except asyncio.CancelledError:
            pass

    def is_running(self) -> bool:
        return bool(self._task and not self._task.done())

    def __str__(self):
        status = "running" if self.is_running() else "stopped"
        return f"{self.name} - {status} - created {self.dt_created}"
