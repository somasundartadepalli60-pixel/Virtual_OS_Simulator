import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_2100(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 2}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 4, 4, 6, 7, 7, 4, 4, 7, 2, 7, 5, 4, 7, 1, 7, 3, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2101(self):
        jobs = [{'arrival': 5, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 5, 4, 2, 7, 7, 4, 4, 2, 2, 6, 4, 4, 2, 4, 5, 4, 7, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2102(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 2, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 3, 6, 6, 1, 0, 5, 7, 7, 2, 2, 1, 7, 3, 3, 4, 0, 7, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2103(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 6, 3, 0, 0, 6, 6, 4, 1, 4, 5, 7, 2, 0, 6, 2, 6, 5, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2104(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 2, 5, 7, 4, 0, 6, 1, 1, 7, 4, 3, 4, 5, 5, 6, 6, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2105(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 0, 4, 6, 5, 1, 0, 3, 0, 6, 7, 0, 0, 0, 7, 5, 1, 4, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2106(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 0, 5, 0, 7, 7, 3, 0, 5, 3, 2, 5, 4, 2, 6, 7, 2, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2107(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 1, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 2, 2, 1, 5, 2, 0, 1, 3, 6, 6, 2, 5, 1, 5, 0, 7, 5, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2108(self):
        jobs = [{'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 1, 6, 4, 7, 6, 2, 1, 7, 7, 1, 7, 7, 1, 7, 6, 0, 2, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2109(self):
        jobs = [{'arrival': 8, 'burst': 7, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 2, 3, 1, 4, 0, 4, 5, 1, 1, 1, 7, 0, 7, 5, 2, 5, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2110(self):
        jobs = [{'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 1, 5, 5, 1, 2, 6, 0, 7, 7, 5, 2, 0, 0, 4, 7, 3, 6, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2111(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 0, 1, 2, 3, 3, 7, 0, 6, 5, 6, 1, 4, 2, 7, 5, 7, 4, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2112(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 5, 3, 0, 5, 4, 4, 7, 3, 1, 1, 7, 7, 0, 1, 5, 2, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2113(self):
        jobs = [{'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 2, 5, 2, 1, 6, 0, 7, 4, 7, 4, 6, 6, 5, 4, 0, 0, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2114(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 3}, {'arrival': 3, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 0, 4, 2, 2, 3, 0, 5, 1, 4, 7, 3, 2, 0, 0, 3, 1, 1, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2115(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 1, 1, 5, 5, 0, 6, 0, 0, 1, 6, 5, 3, 7, 3, 0, 3, 2, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2116(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 4, 2, 6, 3, 2, 1, 2, 3, 1, 3, 7, 5, 1, 3, 1, 1, 7, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2117(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 3}, {'arrival': 2, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 6, 1, 0, 6, 6, 6, 3, 3, 7, 3, 6, 2, 6, 3, 1, 4, 0, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2118(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 5, 2, 7, 2, 6, 7, 0, 3, 1, 5, 1, 6, 1, 3, 3, 4, 5, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2119(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 4, 4, 0, 2, 7, 5, 0, 0, 2, 0, 2, 4, 0, 1, 3, 5, 0, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2120(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 5, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 9, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 3, 1, 0, 0, 5, 4, 0, 5, 0, 1, 3, 3, 1, 0, 4, 2, 3, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2121(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 4, 0, 3, 1, 7, 4, 5, 3, 0, 0, 5, 1, 4, 6, 2, 1, 4, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2122(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 3, 2, 3, 4, 1, 7, 1, 2, 7, 1, 4, 1, 5, 2, 2, 5, 3, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2123(self):
        jobs = [{'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 3, 4, 0, 6, 2, 4, 0, 6, 7, 2, 4, 5, 6, 4, 6, 5, 2, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2124(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 5, 2, 1, 0, 4, 6, 0, 5, 1, 6, 0, 7, 3, 1, 0, 2, 0, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2125(self):
        jobs = [{'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 2, 5, 1, 7, 5, 2, 2, 1, 6, 7, 5, 3, 7, 7, 4, 5, 1, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2126(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 6, 2, 3, 3, 6, 7, 2, 2, 3, 5, 7, 7, 6, 1, 0, 6, 5, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2127(self):
        jobs = [{'arrival': 9, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 3, 3, 5, 1, 1, 1, 4, 1, 7, 7, 6, 1, 4, 0, 4, 4, 2, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2128(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 0, 0, 3, 2, 4, 2, 5, 5, 7, 3, 0, 2, 5, 6, 2, 0, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2129(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 3, 0, 1, 0, 0, 2, 1, 5, 5, 4, 5, 5, 2, 1, 4, 0, 6, 3, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2130(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 4, 0, 0, 0, 1, 6, 0, 1, 5, 6, 2, 5, 6, 3, 5, 6, 3, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2131(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 5, 4, 4, 0, 6, 7, 3, 0, 4, 5, 2, 1, 0, 3, 1, 0, 5, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2132(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 0, 5, 7, 2, 3, 1, 3, 5, 7, 3, 6, 3, 1, 0, 2, 5, 4, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2133(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 1, 6, 1, 7, 0, 5, 1, 2, 6, 4, 3, 6, 6, 1, 6, 0, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2134(self):
        jobs = [{'arrival': 5, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 7, 7, 5, 2, 3, 2, 2, 6, 2, 4, 4, 7, 7, 3, 6, 3, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2135(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 2, 5, 6, 3, 3, 0, 3, 0, 6, 7, 5, 7, 7, 6, 7, 0, 6, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2136(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 0}, {'arrival': 9, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 3, 6, 7, 6, 3, 7, 0, 7, 6, 2, 2, 7, 7, 7, 6, 2, 1, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2137(self):
        jobs = [{'arrival': 4, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 0, 6, 0, 4, 3, 0, 0, 7, 0, 0, 5, 3, 5, 6, 0, 6, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2138(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 6, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 11, 'priority': 2}, {'arrival': 6, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 2, 6, 5, 7, 5, 7, 6, 5, 0, 7, 0, 1, 7, 5, 7, 5, 1, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2139(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 2}, {'arrival': 3, 'burst': 9, 'priority': 2}, {'arrival': 7, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 5, 7, 5, 3, 6, 1, 4, 1, 6, 0, 3, 0, 5, 7, 2, 6, 1, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2140(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 7, 2, 7, 0, 4, 6, 2, 1, 7, 0, 2, 1, 0, 6, 0, 2, 5, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2141(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 4}, {'arrival': 7, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 7, 7, 7, 2, 1, 6, 5, 5, 6, 0, 7, 3, 6, 2, 7, 6, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2142(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 4, 'burst': 11, 'priority': 1}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 10, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 5, 6, 5, 0, 4, 0, 5, 1, 2, 2, 5, 1, 4, 3, 4, 7, 6, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2143(self):
        jobs = [{'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 3, 7, 5, 2, 2, 4, 1, 6, 2, 2, 7, 1, 7, 4, 0, 5, 4, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2144(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 2, 7, 1, 2, 5, 2, 7, 7, 1, 2, 5, 0, 2, 7, 2, 1, 3, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2145(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 7, 5, 1, 6, 7, 2, 1, 5, 5, 0, 5, 6, 4, 7, 2, 3, 5, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2146(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 6, 'priority': 1}, {'arrival': 4, 'burst': 7, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 6, 0, 3, 3, 1, 6, 3, 7, 0, 2, 5, 5, 3, 6, 7, 6, 0, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2147(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 3, 5, 7, 3, 0, 3, 6, 4, 3, 0, 1, 1, 1, 2, 6, 2, 1, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2148(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 1, 0, 7, 6, 1, 2, 4, 4, 2, 5, 7, 5, 2, 6, 3, 7, 6, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2149(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 1, 7, 0, 0, 2, 2, 7, 7, 1, 7, 1, 4, 6, 0, 1, 2, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2150(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 4, 5, 0, 7, 2, 5, 6, 2, 2, 2, 1, 7, 0, 2, 7, 3, 4, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2151(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 0, 5, 5, 5, 5, 1, 3, 7, 2, 1, 0, 7, 6, 5, 2, 2, 3, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2152(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 4, 3, 5, 0, 3, 3, 6, 1, 6, 4, 5, 4, 4, 6, 2, 7, 5, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2153(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 3, 2, 0, 0, 2, 3, 4, 7, 0, 0, 1, 5, 1, 6, 7, 2, 1, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2154(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 2, 2, 4, 3, 0, 3, 7, 1, 3, 4, 1, 3, 6, 7, 4, 7, 2, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2155(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 4, 6, 6, 6, 3, 5, 1, 1, 2, 0, 3, 7, 7, 7, 7, 6, 1, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2156(self):
        jobs = [{'arrival': 6, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 4, 1, 0, 0, 4, 7, 5, 7, 2, 3, 4, 6, 7, 7, 2, 7, 3, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2157(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 3, 4, 6, 0, 7, 2, 0, 5, 7, 2, 3, 0, 4, 6, 0, 2, 7, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2158(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 5, 1, 3, 0, 0, 5, 7, 4, 1, 6, 3, 1, 2, 6, 5, 6, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2159(self):
        jobs = [{'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 6, 1, 4, 6, 7, 7, 2, 1, 3, 4, 7, 7, 3, 4, 5, 2, 6, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2160(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 8, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 7, 7, 6, 2, 4, 6, 2, 0, 0, 2, 2, 1, 3, 4, 4, 3, 6, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2161(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 6, 4, 0, 1, 7, 1, 6, 0, 3, 4, 0, 6, 7, 0, 6, 3, 3, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2162(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 2, 1, 7, 6, 0, 1, 0, 6, 2, 2, 2, 5, 3, 0, 7, 6, 3, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2163(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 4, 6, 4, 3, 4, 4, 2, 1, 3, 4, 3, 0, 3, 7, 5, 0, 3, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2164(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 3, 'burst': 11, 'priority': 0}, {'arrival': 3, 'burst': 9, 'priority': 1}, {'arrival': 8, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 3, 2, 4, 2, 5, 2, 4, 0, 4, 6, 7, 5, 4, 3, 6, 6, 4, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2165(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 5, 4, 7, 0, 6, 6, 6, 2, 0, 7, 6, 1, 0, 3, 7, 7, 4, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2166(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 5, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 3, 6, 7, 1, 3, 2, 0, 4, 5, 4, 3, 4, 0, 1, 3, 4, 1, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2167(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 5, 3, 1, 2, 1, 6, 1, 7, 6, 5, 2, 5, 7, 0, 5, 2, 2, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2168(self):
        jobs = [{'arrival': 1, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 2, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 0, 6, 5, 2, 5, 5, 3, 0, 0, 1, 0, 6, 4, 7, 0, 5, 5, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2169(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 4, 6, 7, 1, 7, 2, 7, 2, 4, 7, 5, 4, 7, 2, 4, 6, 3, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2170(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 3, 5, 4, 4, 2, 3, 2, 0, 1, 3, 1, 2, 0, 5, 2, 7, 0, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2171(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 6, 2, 0, 2, 7, 5, 5, 1, 2, 7, 5, 1, 7, 6, 6, 6, 3, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2172(self):
        jobs = [{'arrival': 2, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 3, 1, 5, 1, 5, 6, 7, 4, 1, 6, 7, 1, 5, 4, 2, 0, 1, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2173(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 1}, {'arrival': 6, 'burst': 1, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 4, 7, 4, 5, 3, 1, 1, 6, 6, 7, 1, 3, 0, 3, 3, 0, 7, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2174(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 0, 0, 1, 3, 2, 6, 4, 6, 6, 6, 3, 6, 0, 7, 5, 6, 1, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2175(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 3, 6, 6, 4, 0, 3, 4, 6, 1, 5, 3, 5, 0, 3, 2, 6, 1, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2176(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 2, 4, 0, 0, 2, 2, 3, 1, 7, 1, 7, 4, 2, 3, 6, 1, 6, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2177(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 7, 2, 6, 1, 2, 1, 6, 6, 0, 6, 6, 6, 5, 5, 1, 4, 7, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2178(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 6, 5, 7, 1, 5, 0, 4, 7, 7, 5, 2, 7, 4, 3, 0, 0, 7, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2179(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 0, 1, 3, 0, 1, 6, 6, 2, 1, 4, 7, 5, 6, 3, 2, 2, 4, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2180(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 5, 6, 4, 6, 0, 7, 3, 6, 6, 3, 6, 3, 5, 0, 2, 1, 1, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2181(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 6, 3, 2, 4, 6, 1, 4, 0, 1, 4, 1, 5, 1, 3, 7, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2182(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 7, 3, 7, 2, 5, 0, 2, 4, 3, 1, 3, 7, 5, 6, 6, 4, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2183(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 11, 'priority': 4}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 5, 3, 0, 0, 2, 0, 4, 0, 7, 7, 1, 4, 4, 0, 0, 4, 2, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2184(self):
        jobs = [{'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 4, 7, 5, 6, 2, 6, 0, 2, 7, 7, 2, 7, 5, 6, 0, 0, 5, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2185(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 1, 5, 7, 6, 1, 7, 5, 7, 2, 0, 7, 0, 4, 6, 1, 3, 5, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2186(self):
        jobs = [{'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 5, 3, 2, 5, 6, 2, 0, 7, 3, 7, 5, 2, 6, 4, 2, 2, 4, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2187(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 2, 3, 5, 7, 6, 3, 7, 4, 5, 5, 1, 0, 2, 3, 1, 4, 7, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2188(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 4, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 4, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 5, 7, 7, 6, 0, 5, 5, 7, 3, 3, 3, 0, 5, 2, 5, 3, 1, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2189(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 0, 2, 5, 1, 2, 2, 1, 3, 5, 0, 0, 2, 3, 1, 5, 7, 4, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2190(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 6, 6, 4, 5, 5, 7, 5, 6, 3, 0, 6, 7, 1, 0, 4, 3, 3, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2191(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 4, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 5, 4, 3, 3, 6, 4, 7, 4, 3, 1, 7, 2, 6, 6, 4, 1, 0, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2192(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 2, 5, 2, 4, 1, 2, 5, 2, 3, 3, 5, 3, 7, 2, 2, 1, 2, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2193(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 3}, {'arrival': 0, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 6, 5, 0, 2, 1, 0, 7, 6, 7, 3, 2, 3, 6, 0, 7, 4, 2, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2194(self):
        jobs = [{'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 6, 1, 5, 6, 4, 6, 2, 7, 2, 5, 1, 0, 0, 3, 6, 1, 0, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2195(self):
        jobs = [{'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 6, 1, 4, 3, 7, 1, 1, 3, 2, 5, 1, 5, 7, 4, 4, 0, 0, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2196(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 6, 1, 1, 2, 5, 7, 2, 3, 6, 5, 5, 3, 3, 6, 3, 2, 3, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2197(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 2}, {'arrival': 6, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 7, 7, 0, 7, 4, 6, 7, 2, 3, 0, 4, 5, 1, 3, 3, 5, 0, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2198(self):
        jobs = [{'arrival': 0, 'burst': 2, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 3, 5, 3, 1, 3, 5, 1, 1, 2, 6, 0, 0, 0, 6, 1, 4, 1, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_2199(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 6, 'priority': 0}, {'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 4, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 0, 6, 2, 4, 4, 5, 1, 0, 0, 7, 4, 0, 5, 0, 5, 5, 7, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
