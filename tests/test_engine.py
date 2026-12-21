import unittest
from fluxara.engine import Scheduler, Task, CyclicDependencyError, ExecutionError

class TestFluxaraEngine(unittest.TestCase):
    def test_basic_execution(self):
        scheduler = Scheduler()
        scheduler.add_task(Task("a", lambda: "result_a"))
        scheduler.add_task(Task("b", lambda: "result_b", dependencies=["a"]))
        
        results = scheduler.execute()
        self.assertEqual(results["a"], "result_a")
        self.assertEqual(results["b"], "result_b")

    def test_cyclic_dependency(self):
        scheduler = Scheduler()
        scheduler.add_task(Task("a", lambda: None, dependencies=["b"]))
        scheduler.add_task(Task("b", lambda: None, dependencies=["a"]))
        
        with self.assertRaises(CyclicDependencyError):
            scheduler.execute()

    def test_missing_dependency(self):
        scheduler = Scheduler()
        scheduler.add_task(Task("a", lambda: None, dependencies=["missing"]))
        
        with self.assertRaises(KeyError):
            scheduler.execute()

    def test_task_failure(self):
        def bad_action():
            raise ValueError("boom")

        scheduler = Scheduler()
        scheduler.add_task(Task("fail", bad_action))
        
        with self.assertRaises(ExecutionError):
            scheduler.execute()

    def test_duplicate_task(self):
        scheduler = Scheduler()
        scheduler.add_task(Task("a", lambda: None))
        with self.assertRaises(ValueError):
            scheduler.add_task(Task("a", lambda: None))

if __name__ == "__main__":
    unittest.main()