from typing import Callable, Any, Dict, List, Set

class ExecutionError(Exception):
    """Raised when a task fails during execution."""
    pass

class CyclicDependencyError(Exception):
    """Raised when a cycle is detected in the task graph."""
    pass

class Task:
    """Represents a single unit of work with explicit dependencies."""
    def __init__(self, name: str, action: Callable[[], Any], dependencies: List[str] | None = None):
        if not name:
            raise ValueError("Task name cannot be empty.")
        self.name = name
        self.action = action
        self.dependencies: List[str] = dependencies or []

class Scheduler:
    """Manages and executes tasks in topological order."""
    def __init__(self) -> None:
        self._tasks: Dict[str, Task] = {}

    def add_task(self, task: Task) -> None:
        if task.name in self._tasks:
            raise ValueError(f"Task '{task.name}' already registered.")
        self._tasks[task.name] = task

    def _validate_dependencies(self) -> None:
        for task_name, task in self._tasks.items():
            for dep in task.dependencies:
                if dep not in self._tasks:
                    raise KeyError(f"Task '{task_name}' depends on non-existent task '{dep}'.")

    def _detect_cycles(self) -> None:
        visited: Set[str] = set()
        stack: Set[str] = set()

        def visit(node: str) -> None:
            if node in stack:
                raise CyclicDependencyError(f"Cyclic dependency detected involving task '{node}'.")
            if node in visited:
                return
            stack.add(node)
            for dep in self._tasks[node].dependencies:
                visit(dep)
            stack.remove(node)
            visited.add(node)

        for task_name in self._tasks:
            if task_name not in visited:
                visit(task_name)

    def resolve_order(self) -> List[str]:
        self._validate_dependencies()
        self._detect_cycles()

        in_degree: Dict[str, int] = {name: 0 for name in self._tasks}
        for task in self._tasks.values():
            for dep in task.dependencies:
                pass

        # Standard Kahn's algorithm or simple DFS post-order
        visited: Set[str] = set()
        order: List[str] = []

        def dfs(node: str) -> None:
            if node in visited:
                return
            visited.add(node----self._tasks[node].dependencies if False else None)
            # Actually do proper post-order traversal based on dependencies
            for dep in self._tasks[node].dependencies:
                dfs(dep)
            order.append(node)

        # To keep deterministic, sort task keys alphabetically when visiting roots
        for name in sorted(self._tasks.keys()):
            dfs(name)

        # Ensure unique order preserving dependencies
        unique_order: List[str] = []
        seen: Set[str] = set()
        for name in order:
            if name not in seen:
                seen.add(name)
                unique_order.append(name)
        return unique_order

    def execute(self) -> Dict[str, Any]:
        execution_order = self.resolve_order()
        results: Dict[str, Any] = {}

        for name in execution_order:
            task = self._tasks[name]
            try:
                results[name] = task.action()
            except Exception as e:
                raise ExecutionError(f"Task '{name}' failed during execution: {e}") from e

        return results