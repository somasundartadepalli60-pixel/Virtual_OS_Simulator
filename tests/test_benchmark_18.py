import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_1800(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 3, 0, 7, 4, 0, 5, 0, 7, 2, 0, 0, 5, 2, 2, 2, 4, 1, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1801(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 4, 2, 0, 2, 3, 4, 6, 7, 0, 1, 1, 5, 3, 7, 0, 0, 0, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1802(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 7, 0, 2, 1, 5, 6, 6, 1, 1, 7, 3, 5, 0, 0, 6, 1, 6, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1803(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 2, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 4, 6, 1, 4, 7, 4, 1, 7, 2, 3, 1, 7, 1, 4, 2, 1, 6, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1804(self):
        jobs = [{'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 6, 5, 2, 4, 4, 1, 5, 2, 3, 3, 2, 6, 0, 1, 4, 5, 7, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1805(self):
        jobs = [{'arrival': 5, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 5, 2, 6, 4, 2, 4, 0, 4, 1, 2, 1, 0, 2, 4, 3, 1, 5, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1806(self):
        jobs = [{'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 3, 6, 1, 2, 2, 3, 2, 6, 0, 7, 1, 7, 4, 4, 7, 1, 0, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1807(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 0, 4, 1, 2, 6, 4, 2, 3, 4, 4, 5, 0, 4, 1, 5, 1, 0, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1808(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 7, 1, 7, 0, 5, 3, 4, 2, 3, 3, 2, 7, 0, 0, 5, 3, 0, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1809(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 3, 1, 5, 7, 6, 1, 5, 3, 2, 0, 1, 4, 7, 3, 5, 0, 1, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1810(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 7, 0, 3, 3, 7, 7, 2, 6, 7, 2, 4, 0, 0, 5, 3, 4, 0, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1811(self):
        jobs = [{'arrival': 5, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 6, 5, 5, 4, 6, 2, 1, 2, 4, 4, 2, 1, 1, 5, 1, 0, 6, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1812(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 4}, {'arrival': 5, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 2, 5, 2, 5, 5, 4, 7, 0, 7, 6, 3, 3, 2, 0, 6, 1, 1, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1813(self):
        jobs = [{'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 2}, {'arrival': 7, 'burst': 7, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 0, 0, 3, 0, 6, 5, 2, 6, 1, 1, 7, 1, 1, 1, 6, 6, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1814(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 3, 0, 2, 6, 1, 2, 5, 5, 0, 5, 4, 1, 1, 2, 4, 4, 6, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1815(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 4, 6, 6, 0, 5, 5, 1, 5, 4, 5, 3, 7, 4, 5, 4, 5, 2, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1816(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 3, 2, 4, 3, 2, 0, 2, 0, 5, 1, 0, 6, 7, 2, 2, 4, 6, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1817(self):
        jobs = [{'arrival': 9, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 4}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 7, 7, 7, 0, 5, 6, 5, 1, 2, 5, 5, 1, 0, 3, 3, 7, 3, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1818(self):
        jobs = [{'arrival': 5, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 6, 7, 5, 6, 7, 5, 0, 0, 3, 2, 1, 1, 0, 2, 5, 5, 5, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1819(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 4}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 7, 2, 7, 2, 4, 3, 6, 3, 7, 0, 6, 1, 0, 0, 6, 7, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1820(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 7, 3, 5, 3, 7, 1, 6, 5, 0, 2, 2, 1, 2, 0, 6, 5, 4, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1821(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 0, 6, 7, 4, 6, 3, 4, 2, 1, 7, 1, 2, 5, 4, 3, 6, 6, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1822(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 0, 2, 3, 5, 0, 2, 7, 2, 7, 1, 5, 0, 0, 4, 3, 5, 3, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1823(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 2, 6, 3, 6, 6, 4, 2, 0, 2, 6, 7, 1, 3, 1, 4, 1, 4, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1824(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 2, 4, 2, 6, 3, 5, 2, 7, 5, 7, 1, 3, 2, 3, 5, 2, 4, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1825(self):
        jobs = [{'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 3, 1, 1, 4, 3, 4, 1, 4, 2, 3, 1, 7, 3, 3, 7, 7, 5, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1826(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 4}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 0, 1, 1, 0, 1, 3, 5, 3, 3, 1, 4, 5, 3, 4, 5, 0, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1827(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 4, 5, 2, 4, 3, 5, 6, 0, 1, 6, 7, 4, 4, 2, 4, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1828(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 7, 'priority': 2}, {'arrival': 9, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 3, 0, 0, 4, 3, 3, 4, 7, 2, 2, 3, 2, 4, 6, 0, 1, 2, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1829(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 2, 7, 1, 6, 6, 5, 4, 2, 1, 4, 2, 6, 0, 5, 0, 6, 4, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1830(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 11, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 1, 0, 7, 4, 2, 3, 5, 2, 7, 3, 2, 7, 7, 5, 3, 1, 3, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1831(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 0, 6, 7, 4, 0, 6, 3, 3, 4, 5, 7, 7, 2, 3, 2, 2, 4, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1832(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 4}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 7, 0, 5, 4, 1, 4, 6, 0, 1, 2, 1, 1, 0, 6, 1, 7, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1833(self):
        jobs = [{'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 2, 2, 6, 4, 0, 0, 4, 4, 1, 5, 7, 7, 5, 4, 1, 0, 1, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1834(self):
        jobs = [{'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 7, 3, 2, 5, 0, 7, 4, 2, 5, 7, 3, 4, 5, 3, 2, 4, 6, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1835(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 6, 3, 6, 4, 1, 5, 3, 5, 3, 1, 3, 1, 2, 3, 5, 6, 6, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1836(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 4, 6, 7, 2, 0, 5, 2, 0, 2, 1, 1, 6, 7, 7, 2, 7, 0, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1837(self):
        jobs = [{'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 0, 2, 7, 3, 5, 2, 7, 6, 5, 5, 1, 0, 5, 6, 5, 2, 4, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1838(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 7, 3, 2, 4, 7, 4, 6, 1, 1, 2, 2, 1, 2, 6, 1, 3, 7, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1839(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 0, 0, 0, 4, 6, 2, 6, 0, 7, 1, 4, 7, 6, 1, 7, 3, 5, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1840(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 4, 'priority': 0}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 10, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 2, 5, 3, 2, 6, 0, 0, 2, 1, 2, 7, 5, 6, 4, 4, 6, 2, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1841(self):
        jobs = [{'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 2}, {'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 3, 2, 4, 4, 0, 0, 2, 2, 1, 2, 7, 6, 0, 1, 4, 7, 6, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1842(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 1}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 2, 5, 3, 7, 1, 2, 5, 3, 5, 3, 4, 0, 2, 6, 6, 4, 3, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1843(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 2, 'priority': 2}, {'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 0, 0, 4, 1, 2, 4, 3, 4, 2, 7, 6, 0, 0, 0, 1, 5, 7, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1844(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 7, 0, 4, 3, 2, 6, 0, 6, 4, 5, 4, 3, 1, 7, 2, 6, 5, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1845(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 4, 0, 5, 4, 7, 6, 1, 3, 5, 0, 1, 7, 5, 2, 4, 7, 2, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1846(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 5, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 7, 1, 0, 5, 1, 1, 1, 3, 6, 0, 1, 6, 1, 4, 0, 4, 7, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1847(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 6, 4, 7, 1, 1, 7, 3, 6, 6, 3, 3, 4, 2, 3, 1, 3, 0, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1848(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 10, 'priority': 2}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 11, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 1, 1, 6, 4, 6, 7, 1, 4, 5, 0, 5, 6, 2, 4, 6, 0, 3, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1849(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 1, 3, 2, 7, 4, 5, 0, 1, 3, 6, 2, 5, 5, 2, 3, 3, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1850(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 10, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 2, 7, 2, 0, 4, 7, 0, 7, 0, 4, 5, 3, 6, 4, 7, 2, 1, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1851(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 4, 6, 5, 7, 0, 0, 6, 0, 5, 0, 2, 4, 6, 4, 0, 4, 3, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1852(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 4, 4, 1, 4, 2, 7, 6, 4, 0, 4, 1, 6, 7, 3, 4, 7, 5, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1853(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 0, 'burst': 5, 'priority': 2}, {'arrival': 9, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 1, 2, 7, 4, 2, 7, 4, 6, 6, 3, 4, 4, 0, 5, 4, 6, 1, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1854(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 7, 3, 1, 3, 6, 4, 7, 0, 4, 7, 7, 6, 7, 4, 3, 3, 3, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1855(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 7, 5, 3, 0, 6, 6, 2, 7, 2, 5, 0, 4, 7, 1, 7, 1, 2, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1856(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 2}, {'arrival': 9, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 1, 5, 1, 3, 1, 0, 4, 1, 7, 2, 1, 2, 3, 2, 5, 3, 3, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1857(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 5, 2, 7, 1, 4, 3, 2, 1, 5, 3, 5, 3, 1, 2, 6, 5, 5, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1858(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 2, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 1, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 4, 6, 5, 4, 6, 2, 7, 1, 1, 7, 6, 0, 3, 2, 1, 4, 4, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1859(self):
        jobs = [{'arrival': 5, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 5, 7, 0, 7, 6, 1, 5, 0, 4, 7, 1, 7, 0, 7, 0, 7, 7, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1860(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 2, 7, 7, 3, 5, 3, 6, 4, 3, 2, 3, 0, 1, 2, 4, 2, 5, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1861(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 4, 1, 4, 7, 5, 2, 4, 3, 4, 4, 1, 2, 3, 3, 5, 0, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1862(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 4, 5, 2, 4, 1, 2, 2, 0, 0, 3, 4, 3, 4, 5, 5, 2, 2, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1863(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 2, 'priority': 4}, {'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 5, 4, 3, 0, 2, 1, 6, 5, 3, 3, 2, 3, 1, 6, 7, 7, 5, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1864(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 4, 2, 4, 5, 1, 2, 2, 2, 6, 0, 7, 1, 4, 5, 3, 0, 5, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1865(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 2}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 5, 4, 1, 7, 3, 2, 5, 6, 1, 0, 3, 0, 7, 2, 6, 4, 3, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1866(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 1, 2, 7, 1, 2, 3, 0, 6, 3, 0, 3, 4, 7, 2, 4, 4, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1867(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 4, 3, 2, 6, 3, 4, 0, 0, 0, 7, 6, 7, 7, 3, 6, 2, 1, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1868(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 2, 6, 7, 1, 0, 5, 0, 2, 3, 7, 5, 6, 4, 3, 6, 2, 2, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1869(self):
        jobs = [{'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 8, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 5, 1, 2, 1, 6, 3, 3, 3, 0, 6, 7, 0, 3, 7, 7, 6, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1870(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 7, 5, 0, 4, 7, 4, 7, 0, 0, 1, 3, 1, 3, 0, 5, 1, 3, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1871(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 0, 'burst': 5, 'priority': 4}, {'arrival': 8, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 3, 3, 5, 5, 7, 4, 2, 3, 5, 5, 4, 7, 5, 4, 3, 5, 5, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1872(self):
        jobs = [{'arrival': 4, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 1, 6, 5, 4, 0, 5, 0, 2, 6, 6, 7, 7, 1, 6, 4, 6, 0, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1873(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 8, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 3, 7, 6, 5, 0, 0, 7, 6, 2, 0, 7, 3, 5, 5, 3, 5, 5, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1874(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 7, 3, 0, 3, 6, 4, 6, 7, 4, 1, 0, 7, 0, 4, 7, 6, 0, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1875(self):
        jobs = [{'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 4, 1, 2, 5, 6, 5, 4, 5, 0, 2, 7, 0, 3, 1, 2, 0, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1876(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 3, 1, 3, 0, 0, 1, 4, 4, 0, 2, 1, 0, 2, 6, 3, 1, 5, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1877(self):
        jobs = [{'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 9, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 7, 1, 4, 0, 3, 3, 6, 6, 6, 5, 2, 0, 4, 1, 5, 7, 4, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1878(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 3}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 0, 7, 0, 3, 5, 0, 0, 1, 6, 0, 1, 2, 1, 5, 1, 3, 3, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1879(self):
        jobs = [{'arrival': 3, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 8, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 7, 1, 1, 7, 3, 6, 7, 5, 3, 7, 1, 6, 6, 2, 7, 6, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1880(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 0}, {'arrival': 4, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 3, 2, 2, 7, 1, 3, 3, 4, 3, 0, 3, 6, 4, 4, 6, 2, 7, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1881(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 8, 'burst': 4, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 6, 0, 0, 6, 2, 4, 5, 5, 1, 4, 3, 7, 0, 2, 1, 1, 0, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1882(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 7, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 0, 7, 0, 4, 1, 5, 0, 3, 4, 5, 0, 4, 7, 1, 3, 7, 6, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1883(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 8, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 5, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 3, 4, 6, 0, 0, 3, 3, 4, 5, 7, 5, 1, 2, 7, 0, 6, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1884(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 0, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 3, 7, 7, 7, 1, 1, 7, 2, 4, 3, 5, 5, 0, 6, 7, 2, 0, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1885(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 4, 0, 7, 3, 5, 7, 5, 5, 4, 7, 4, 3, 5, 4, 5, 5, 1, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1886(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 7, 4, 4, 7, 7, 2, 5, 3, 0, 6, 5, 6, 1, 2, 4, 0, 3, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1887(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 1, 2, 5, 4, 4, 1, 1, 5, 7, 5, 1, 0, 1, 4, 1, 0, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1888(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 5, 7, 6, 1, 1, 3, 2, 2, 5, 3, 0, 5, 2, 5, 4, 0, 3, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1889(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 5, 3, 1, 5, 2, 7, 3, 4, 6, 5, 1, 0, 7, 1, 6, 3, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1890(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 2, 3, 3, 6, 7, 1, 7, 1, 1, 2, 0, 6, 4, 6, 4, 6, 3, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1891(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 2, 'priority': 4}, {'arrival': 1, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 7, 2, 1, 4, 0, 5, 5, 5, 3, 0, 5, 7, 4, 6, 4, 2, 5, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1892(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 0, 1, 0, 1, 6, 4, 0, 7, 0, 6, 6, 5, 1, 1, 0, 2, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1893(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 4, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 5, 3, 1, 7, 4, 1, 2, 3, 2, 4, 3, 4, 0, 0, 4, 2, 2, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1894(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 1, 'priority': 3}, {'arrival': 1, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 1, 6, 7, 5, 5, 4, 3, 1, 2, 5, 7, 0, 3, 6, 6, 5, 3, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1895(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 9, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 4, 3, 2, 1, 7, 6, 6, 1, 7, 7, 3, 4, 6, 3, 3, 0, 1, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1896(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 6, 3, 5, 7, 5, 6, 2, 3, 4, 4, 7, 0, 4, 4, 5, 5, 5, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1897(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 2, 5, 3, 5, 3, 2, 1, 6, 3, 5, 3, 3, 6, 0, 2, 0, 5, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1898(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 5, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 7, 2, 1, 2, 7, 0, 4, 3, 2, 4, 5, 4, 2, 0, 5, 1, 4, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1899(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 1, 4, 2, 2, 7, 0, 6, 3, 1, 2, 2, 7, 4, 7, 2, 6, 6, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
