import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_0600(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 5, 5, 1, 2, 0, 1, 2, 2, 0, 6, 2, 7, 0, 6, 6, 4, 1, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0601(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 1, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 5, 3, 3, 7, 5, 4, 6, 3, 3, 7, 0, 6, 3, 0, 0, 1, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0602(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 5, 3, 2, 2, 2, 0, 7, 3, 2, 6, 1, 0, 2, 2, 5, 6, 1, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0603(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 7, 2, 6, 2, 5, 1, 3, 2, 7, 1, 0, 0, 1, 2, 2, 4, 7, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0604(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 9, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 3, 1, 5, 7, 5, 4, 5, 6, 0, 0, 7, 3, 7, 6, 7, 5, 0, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0605(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 4, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 1, 0, 7, 1, 0, 7, 7, 2, 5, 6, 7, 4, 3, 2, 2, 0, 4, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0606(self):
        jobs = [{'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 3, 0, 3, 2, 6, 6, 5, 2, 6, 0, 1, 2, 6, 1, 5, 5, 1, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0607(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 6, 0, 0, 4, 4, 1, 3, 0, 2, 5, 0, 3, 2, 4, 2, 5, 6, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0608(self):
        jobs = [{'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 1, 5, 6, 7, 6, 2, 7, 4, 2, 6, 6, 0, 7, 6, 4, 6, 6, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0609(self):
        jobs = [{'arrival': 9, 'burst': 5, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 4, 4, 4, 3, 5, 7, 5, 4, 1, 0, 4, 1, 5, 5, 1, 3, 7, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0610(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 0}, {'arrival': 3, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 4, 0, 1, 4, 5, 3, 4, 0, 1, 6, 4, 1, 6, 5, 2, 0, 7, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0611(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 0, 0, 6, 7, 5, 2, 0, 3, 3, 0, 3, 4, 1, 2, 5, 5, 6, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0612(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 9, 'burst': 10, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 7, 1, 5, 1, 3, 5, 3, 0, 5, 4, 5, 5, 4, 6, 6, 6, 4, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0613(self):
        jobs = [{'arrival': 2, 'burst': 2, 'priority': 4}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 6, 0, 6, 6, 5, 0, 6, 7, 2, 6, 0, 0, 4, 0, 5, 4, 5, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0614(self):
        jobs = [{'arrival': 3, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 2, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 7, 2, 6, 5, 5, 6, 7, 6, 5, 3, 2, 1, 2, 5, 7, 4, 3, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0615(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 6, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 4, 7, 2, 4, 6, 3, 4, 5, 3, 7, 6, 0, 7, 0, 2, 3, 7, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0616(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 3, 4, 3, 1, 2, 5, 3, 3, 4, 5, 0, 6, 0, 1, 1, 3, 2, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0617(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 2, 'priority': 2}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 1, 0, 3, 0, 4, 3, 4, 2, 1, 2, 1, 2, 7, 5, 3, 5, 0, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0618(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 5, 2, 0, 7, 7, 7, 6, 1, 2, 2, 3, 7, 7, 5, 2, 3, 5, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0619(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 1, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 5, 6, 2, 4, 7, 1, 2, 1, 0, 2, 7, 7, 4, 7, 2, 3, 7, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0620(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 3, 0, 1, 6, 3, 5, 0, 1, 4, 0, 2, 7, 1, 1, 5, 7, 1, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0621(self):
        jobs = [{'arrival': 9, 'burst': 10, 'priority': 4}, {'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 5, 0, 3, 3, 3, 0, 3, 5, 2, 4, 6, 6, 1, 1, 6, 5, 1, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0622(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 0, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 0, 7, 2, 2, 0, 3, 0, 4, 0, 1, 5, 3, 4, 1, 4, 5, 4, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0623(self):
        jobs = [{'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 4, 4, 1, 4, 3, 0, 6, 6, 5, 5, 1, 1, 0, 7, 3, 0, 0, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0624(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 6, 7, 5, 4, 3, 6, 0, 6, 4, 0, 3, 1, 3, 0, 2, 5, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0625(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 3, 2, 7, 7, 7, 2, 1, 4, 6, 0, 1, 4, 7, 0, 4, 2, 7, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0626(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 1, 0, 1, 1, 1, 7, 7, 5, 4, 7, 4, 3, 2, 0, 0, 4, 7, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0627(self):
        jobs = [{'arrival': 9, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 1}, {'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 3, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 5, 4, 2, 2, 4, 4, 1, 1, 7, 4, 7, 4, 4, 7, 3, 4, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0628(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 4, 6, 0, 3, 7, 5, 0, 6, 4, 3, 1, 0, 0, 5, 5, 3, 5, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0629(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 5, 1, 5, 6, 6, 0, 1, 3, 1, 5, 5, 1, 5, 4, 5, 3, 3, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0630(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 4, 2, 6, 0, 0, 6, 1, 4, 4, 1, 2, 2, 5, 6, 6, 1, 5, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0631(self):
        jobs = [{'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 0, 6, 3, 0, 1, 5, 7, 6, 5, 0, 7, 6, 5, 5, 7, 2, 5, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0632(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 0, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 5, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 2, 3, 0, 1, 6, 6, 7, 3, 0, 1, 2, 4, 2, 2, 5, 6, 5, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0633(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 2, 7, 6, 1, 4, 1, 7, 0, 7, 0, 0, 0, 1, 2, 6, 2, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0634(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 8, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 6, 5, 2, 6, 4, 1, 3, 0, 5, 2, 3, 7, 3, 0, 7, 7, 0, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0635(self):
        jobs = [{'arrival': 5, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 5, 6, 0, 4, 2, 0, 5, 3, 4, 7, 1, 7, 2, 7, 6, 3, 5, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0636(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 5, 0, 2, 3, 4, 1, 2, 5, 1, 0, 0, 6, 0, 5, 4, 0, 4, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0637(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 9, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 3, 2, 1, 4, 4, 1, 6, 0, 6, 4, 1, 2, 3, 4, 5, 5, 3, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0638(self):
        jobs = [{'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 2, 7, 5, 0, 1, 5, 5, 0, 3, 3, 5, 2, 2, 5, 3, 7, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0639(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 2, 7, 1, 4, 7, 3, 1, 4, 3, 4, 2, 5, 3, 3, 4, 0, 0, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0640(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 6, 6, 4, 6, 2, 4, 6, 5, 3, 1, 5, 2, 0, 7, 3, 1, 1, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0641(self):
        jobs = [{'arrival': 0, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 3, 5, 6, 0, 3, 0, 3, 0, 0, 6, 4, 3, 7, 1, 0, 5, 0, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0642(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 1, 'priority': 4}, {'arrival': 6, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 7, 1, 6, 2, 0, 4, 7, 1, 2, 7, 7, 6, 0, 2, 2, 3, 6, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0643(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 2, 6, 3, 1, 2, 5, 2, 4, 0, 3, 2, 1, 0, 3, 4, 2, 7, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0644(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 5, 2, 2, 5, 0, 1, 4, 2, 3, 2, 6, 7, 0, 7, 0, 0, 0, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0645(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 5, 4, 5, 4, 1, 5, 0, 1, 2, 0, 5, 5, 7, 5, 1, 2, 7, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0646(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 4}, {'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 7, 7, 5, 4, 1, 5, 2, 6, 5, 5, 6, 0, 5, 4, 3, 2, 0, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0647(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 8, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 1, 2, 7, 2, 4, 7, 2, 6, 1, 2, 3, 0, 0, 1, 4, 2, 3, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0648(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 2, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 2, 5, 4, 0, 6, 6, 0, 4, 4, 1, 4, 1, 2, 5, 4, 3, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0649(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 0, 5, 4, 4, 5, 4, 2, 0, 5, 3, 4, 3, 1, 1, 2, 5, 4, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0650(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 11, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 3, 0, 5, 0, 3, 3, 2, 4, 1, 6, 2, 2, 0, 2, 7, 7, 3, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0651(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 3, 5, 0, 0, 0, 2, 0, 5, 5, 3, 1, 6, 2, 0, 6, 2, 0, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0652(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 4}, {'arrival': 7, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 4, 7, 0, 4, 4, 0, 5, 4, 0, 1, 3, 1, 7, 7, 4, 3, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0653(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 6, 1, 4, 5, 6, 7, 5, 4, 1, 1, 4, 0, 1, 3, 2, 3, 7, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0654(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 7, 4, 1, 6, 4, 6, 1, 5, 6, 4, 2, 2, 2, 7, 6, 3, 1, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0655(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 3, 5, 7, 2, 7, 0, 2, 0, 6, 6, 3, 1, 1, 7, 4, 5, 0, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0656(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 4, 1, 0, 0, 5, 6, 3, 6, 1, 5, 6, 4, 7, 0, 4, 1, 6, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0657(self):
        jobs = [{'arrival': 5, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 11, 'priority': 2}, {'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 5, 4, 6, 0, 4, 3, 5, 6, 2, 4, 4, 2, 0, 0, 5, 6, 4, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0658(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 0, 6, 0, 4, 0, 3, 0, 6, 5, 6, 2, 4, 2, 1, 7, 4, 4, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0659(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 2, 3, 7, 1, 0, 3, 5, 3, 6, 1, 1, 3, 4, 4, 0, 2, 4, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0660(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 0, 7, 1, 1, 2, 1, 4, 2, 0, 5, 5, 7, 5, 5, 5, 0, 7, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0661(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 6, 5, 0, 5, 2, 7, 1, 5, 6, 4, 6, 4, 4, 6, 1, 1, 2, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0662(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 11, 'priority': 4}, {'arrival': 0, 'burst': 10, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 4, 7, 7, 5, 2, 5, 3, 2, 2, 6, 1, 3, 7, 1, 0, 1, 3, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0663(self):
        jobs = [{'arrival': 9, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 11, 'priority': 4}, {'arrival': 5, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 3}, {'arrival': 4, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 4, 6, 1, 7, 2, 7, 5, 2, 1, 2, 5, 7, 1, 7, 3, 0, 3, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0664(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 3, 6, 6, 6, 4, 0, 6, 2, 4, 6, 7, 2, 0, 1, 4, 6, 3, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0665(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 7, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 5, 7, 4, 2, 2, 4, 2, 2, 7, 0, 0, 6, 3, 6, 0, 1, 4, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0666(self):
        jobs = [{'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 8, 'burst': 1, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 4, 1, 4, 2, 2, 4, 6, 5, 4, 1, 4, 3, 0, 2, 0, 0, 0, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0667(self):
        jobs = [{'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 7, 7, 5, 3, 2, 7, 6, 0, 2, 0, 1, 1, 7, 7, 2, 5, 0, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0668(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 3, 7, 7, 6, 1, 6, 5, 1, 3, 5, 4, 4, 4, 3, 5, 7, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0669(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 2, 6, 6, 1, 7, 2, 4, 3, 3, 5, 4, 6, 2, 6, 3, 3, 3, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0670(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 4, 4, 4, 5, 6, 2, 0, 6, 6, 6, 6, 6, 0, 6, 1, 0, 7, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0671(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 7, 4, 7, 5, 2, 0, 0, 7, 3, 1, 6, 4, 6, 7, 4, 2, 0, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0672(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 8, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 0, 4, 0, 0, 2, 7, 5, 0, 6, 5, 4, 3, 0, 4, 5, 5, 2, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0673(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 7, 'priority': 1}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 6, 7, 4, 0, 6, 0, 2, 0, 3, 3, 1, 0, 2, 1, 1, 4, 2, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0674(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 3}, {'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 2, 5, 3, 5, 6, 5, 2, 5, 3, 2, 1, 5, 6, 2, 3, 5, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0675(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 0, 7, 6, 2, 6, 4, 0, 5, 7, 4, 2, 6, 5, 7, 3, 2, 6, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0676(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 5, 5, 7, 7, 3, 1, 0, 1, 4, 5, 7, 6, 1, 5, 4, 6, 7, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0677(self):
        jobs = [{'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 1, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 7, 0, 5, 6, 7, 5, 2, 1, 3, 6, 7, 5, 6, 5, 4, 7, 1, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0678(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 2}, {'arrival': 0, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 2, 1, 7, 0, 6, 2, 6, 2, 4, 3, 0, 3, 1, 1, 0, 4, 1, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0679(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 4}, {'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 3, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 5, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 6, 0, 4, 0, 2, 2, 6, 5, 6, 0, 7, 3, 5, 0, 1, 0, 2, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0680(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 5, 4, 7, 4, 2, 1, 1, 5, 6, 1, 3, 5, 2, 3, 7, 4, 7, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0681(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 4, 0, 7, 7, 6, 2, 1, 0, 1, 0, 4, 4, 3, 2, 0, 1, 1, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0682(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 0, 1, 4, 0, 6, 5, 7, 7, 6, 4, 4, 3, 7, 5, 0, 7, 3, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0683(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 2, 7, 3, 1, 7, 2, 4, 5, 1, 1, 3, 2, 0, 6, 7, 2, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0684(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 11, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 1, 6, 0, 2, 4, 4, 4, 0, 5, 3, 5, 0, 2, 4, 4, 3, 4, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0685(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 1, 7, 2, 7, 0, 5, 1, 4, 3, 2, 3, 2, 7, 2, 7, 6, 4, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0686(self):
        jobs = [{'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 4, 4, 5, 1, 6, 2, 5, 7, 2, 0, 1, 0, 1, 5, 0, 5, 4, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0687(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 5, 5, 5, 1, 6, 6, 2, 2, 3, 2, 1, 1, 0, 1, 4, 6, 6, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0688(self):
        jobs = [{'arrival': 4, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 9, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 8, 'priority': 0}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 3, 0, 3, 3, 6, 5, 2, 6, 2, 7, 5, 6, 2, 6, 0, 7, 7, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0689(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 4}, {'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 0, 4, 4, 0, 6, 0, 7, 6, 3, 1, 6, 3, 7, 2, 7, 2, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0690(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 11, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 3, 6, 1, 6, 7, 2, 1, 0, 1, 3, 0, 5, 7, 4, 3, 5, 5, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0691(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 3, 5, 1, 4, 6, 4, 2, 2, 1, 5, 4, 0, 5, 7, 4, 1, 0, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0692(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 1}, {'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 8, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 4, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 2, 4, 6, 4, 3, 6, 3, 0, 1, 7, 7, 7, 4, 3, 4, 6, 5, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0693(self):
        jobs = [{'arrival': 3, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 5, 4, 6, 1, 6, 3, 4, 7, 2, 3, 6, 2, 0, 1, 7, 0, 1, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0694(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 4, 7, 6, 3, 3, 5, 1, 1, 4, 0, 7, 5, 1, 2, 2, 3, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0695(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 1, 4, 0, 6, 2, 6, 2, 5, 4, 5, 2, 1, 3, 3, 6, 0, 4, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0696(self):
        jobs = [{'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 0, 1, 1, 6, 3, 0, 5, 1, 6, 0, 3, 1, 4, 6, 4, 5, 4, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0697(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 2}, {'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 4, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 0, 7, 3, 0, 4, 5, 3, 0, 6, 2, 4, 6, 1, 3, 2, 4, 7, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0698(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 4, 1, 6, 2, 1, 0, 6, 4, 4, 5, 3, 4, 3, 7, 3, 7, 1, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_0699(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 0}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 0, 1, 1, 6, 7, 0, 5, 6, 5, 1, 4, 4, 4, 6, 7, 6, 4, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
