import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_1700(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 2, 2, 4, 6, 2, 2, 4, 1, 2, 1, 0, 2, 4, 0, 5, 1, 0, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1701(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 3, 2, 3, 2, 3, 4, 3, 1, 7, 2, 4, 6, 3, 3, 4, 2, 4, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1702(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 1, 4, 1, 0, 2, 3, 2, 7, 3, 6, 2, 5, 3, 6, 0, 0, 5, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1703(self):
        jobs = [{'arrival': 6, 'burst': 7, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 0, 2, 6, 5, 6, 3, 1, 6, 5, 3, 5, 4, 7, 6, 2, 6, 5, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1704(self):
        jobs = [{'arrival': 3, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 1, 6, 2, 7, 7, 5, 7, 7, 3, 1, 6, 6, 3, 0, 2, 3, 2, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1705(self):
        jobs = [{'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 5, 1, 5, 7, 3, 5, 0, 1, 3, 4, 3, 7, 0, 4, 6, 3, 7, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1706(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 7, 5, 7, 6, 0, 1, 1, 5, 6, 5, 2, 3, 4, 3, 5, 4, 5, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1707(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 5, 4, 5, 3, 7, 3, 7, 0, 5, 1, 3, 1, 6, 5, 2, 7, 1, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1708(self):
        jobs = [{'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 0, 4, 0, 4, 6, 3, 7, 1, 2, 5, 6, 5, 4, 7, 0, 6, 6, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1709(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 7, 'burst': 1, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 4, 4, 7, 1, 2, 4, 4, 1, 3, 6, 6, 7, 2, 2, 5, 5, 7, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1710(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 0}, {'arrival': 3, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 0, 5, 5, 4, 5, 1, 3, 7, 4, 1, 2, 1, 2, 3, 5, 2, 0, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1711(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 6, 2, 7, 3, 6, 1, 4, 1, 0, 6, 3, 0, 1, 5, 2, 0, 3, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1712(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 6, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 2, 3, 0, 2, 2, 6, 5, 5, 4, 3, 6, 1, 5, 5, 7, 1, 3, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1713(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 0, 4, 4, 7, 7, 4, 0, 2, 1, 6, 0, 4, 0, 6, 6, 5, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1714(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 0, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 3, 3, 5, 6, 0, 6, 2, 5, 1, 4, 2, 7, 3, 5, 0, 0, 4, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1715(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 6, 2, 2, 1, 0, 7, 3, 4, 1, 4, 0, 3, 2, 5, 3, 1, 5, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1716(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 7, 1, 1, 6, 3, 5, 2, 6, 7, 4, 6, 5, 2, 3, 1, 1, 2, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1717(self):
        jobs = [{'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 10, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 7, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 3, 3, 6, 1, 3, 3, 6, 6, 7, 6, 2, 0, 5, 7, 7, 0, 3, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1718(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 2, 0, 7, 4, 5, 6, 3, 1, 7, 2, 4, 6, 1, 1, 5, 6, 3, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1719(self):
        jobs = [{'arrival': 6, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 4}, {'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 0, 1, 7, 2, 7, 4, 6, 0, 0, 5, 4, 3, 1, 5, 1, 0, 1, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1720(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 4}, {'arrival': 5, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 4, 0, 3, 5, 1, 1, 3, 4, 5, 6, 6, 4, 7, 0, 4, 7, 7, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1721(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 1, 5, 4, 4, 6, 5, 0, 3, 2, 1, 5, 2, 7, 3, 6, 5, 0, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1722(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 0, 3, 7, 3, 5, 4, 0, 6, 5, 2, 1, 2, 4, 4, 2, 3, 7, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1723(self):
        jobs = [{'arrival': 3, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 2, 5, 6, 4, 3, 7, 3, 5, 2, 6, 0, 4, 0, 4, 2, 1, 3, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1724(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 7, 0, 0, 7, 1, 3, 6, 1, 1, 1, 4, 1, 2, 0, 2, 4, 3, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1725(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 3, 5, 2, 5, 6, 1, 2, 6, 6, 0, 2, 5, 1, 6, 6, 0, 5, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1726(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 7, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 2, 5, 7, 6, 6, 5, 0, 0, 5, 7, 3, 5, 5, 0, 2, 5, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1727(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 1}, {'arrival': 5, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 2, 'priority': 2}, {'arrival': 5, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 5, 7, 3, 6, 0, 4, 5, 5, 6, 0, 7, 1, 7, 7, 1, 7, 1, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1728(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 1, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 0, 2, 3, 7, 5, 0, 4, 0, 5, 5, 4, 4, 1, 0, 1, 2, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1729(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 3, 6, 0, 0, 1, 6, 4, 5, 0, 4, 7, 7, 6, 7, 6, 3, 0, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1730(self):
        jobs = [{'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 5, 1, 0, 3, 1, 4, 7, 3, 0, 1, 6, 5, 1, 2, 5, 3, 7, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1731(self):
        jobs = [{'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 8, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 6, 7, 4, 4, 4, 5, 0, 2, 1, 5, 6, 1, 1, 0, 0, 3, 2, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1732(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 5, 6, 6, 0, 1, 3, 4, 2, 2, 4, 4, 6, 1, 0, 5, 7, 5, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1733(self):
        jobs = [{'arrival': 8, 'burst': 9, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 4, 6, 5, 1, 1, 1, 0, 1, 0, 7, 4, 4, 5, 4, 5, 4, 0, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1734(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 1, 6, 4, 3, 0, 6, 6, 6, 2, 6, 4, 0, 5, 0, 2, 6, 4, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1735(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 1, 5, 5, 7, 7, 3, 2, 0, 4, 7, 3, 3, 6, 1, 6, 0, 7, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1736(self):
        jobs = [{'arrival': 4, 'burst': 4, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 2, 5, 2, 7, 4, 6, 7, 5, 7, 5, 1, 6, 0, 1, 5, 0, 7, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1737(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 4, 'burst': 7, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 3, 0, 4, 6, 2, 5, 3, 7, 1, 7, 7, 6, 4, 0, 3, 3, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1738(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 7, 0, 1, 2, 0, 1, 3, 6, 3, 0, 4, 7, 0, 4, 4, 2, 5, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1739(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 5, 7, 3, 0, 2, 1, 7, 5, 1, 1, 1, 3, 6, 0, 1, 2, 0, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1740(self):
        jobs = [{'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 0}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 2, 1, 7, 5, 0, 4, 2, 3, 7, 4, 7, 5, 1, 7, 7, 6, 1, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1741(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 1, 1, 6, 6, 4, 2, 1, 0, 6, 3, 4, 5, 1, 1, 6, 4, 4, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1742(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 0, 1, 1, 0, 4, 6, 6, 4, 1, 3, 5, 3, 5, 0, 6, 0, 7, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1743(self):
        jobs = [{'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 1, 7, 2, 5, 7, 6, 4, 0, 4, 3, 6, 4, 2, 2, 7, 6, 1, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1744(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 5, 7, 4, 2, 6, 1, 0, 1, 7, 3, 4, 1, 4, 1, 5, 1, 5, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1745(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 5, 1, 1, 1, 4, 0, 4, 5, 0, 1, 5, 2, 4, 3, 1, 2, 1, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1746(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 2, 0, 5, 4, 4, 7, 6, 7, 0, 4, 0, 7, 6, 4, 4, 6, 1, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1747(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 2, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 1, 7, 6, 4, 4, 1, 7, 5, 4, 0, 5, 2, 6, 2, 6, 2, 4, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1748(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 5, 6, 2, 6, 7, 5, 7, 0, 6, 6, 5, 4, 5, 6, 0, 2, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1749(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 6, 5, 6, 2, 4, 6, 5, 0, 2, 3, 5, 5, 5, 5, 3, 7, 4, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1750(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 5, 2, 4, 7, 2, 5, 0, 2, 0, 0, 0, 7, 6, 0, 7, 2, 0, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1751(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 4, 1, 7, 5, 5, 1, 2, 7, 0, 4, 6, 7, 6, 3, 4, 2, 5, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1752(self):
        jobs = [{'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 7, 5, 3, 3, 1, 4, 2, 1, 5, 1, 3, 1, 0, 6, 1, 0, 7, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1753(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 5, 6, 3, 4, 6, 6, 0, 1, 6, 2, 2, 0, 7, 5, 7, 0, 6, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1754(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 3, 7, 2, 7, 0, 7, 7, 3, 6, 5, 7, 3, 4, 3, 2, 6, 4, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1755(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 6, 5, 3, 6, 2, 5, 0, 6, 1, 2, 7, 4, 3, 7, 6, 5, 0, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1756(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 8, 'priority': 3}, {'arrival': 5, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 2}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 4, 6, 4, 5, 1, 3, 0, 1, 4, 2, 1, 3, 4, 2, 5, 4, 7, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1757(self):
        jobs = [{'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 0, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 6, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 2, 0, 2, 5, 5, 4, 7, 6, 4, 1, 0, 5, 2, 7, 4, 2, 1, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1758(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 3, 7, 0, 7, 3, 1, 3, 7, 0, 7, 1, 5, 5, 1, 6, 6, 5, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1759(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 0, 3, 4, 4, 3, 3, 1, 6, 6, 5, 7, 5, 7, 5, 2, 3, 1, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1760(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 6, 2, 6, 4, 4, 4, 3, 4, 7, 5, 0, 6, 1, 6, 3, 1, 2, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1761(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 2}, {'arrival': 9, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 3, 6, 3, 5, 0, 1, 5, 1, 5, 5, 5, 4, 6, 4, 3, 4, 6, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1762(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 6, 7, 1, 6, 5, 3, 1, 2, 4, 7, 4, 7, 2, 3, 2, 4, 5, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1763(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 3, 6, 7, 1, 3, 7, 0, 3, 2, 4, 0, 1, 1, 5, 1, 0, 6, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1764(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 6, 1, 6, 5, 0, 4, 5, 2, 5, 4, 3, 4, 3, 2, 1, 5, 7, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1765(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 6, 1, 6, 4, 7, 1, 3, 2, 7, 4, 0, 6, 1, 2, 5, 2, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1766(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 2, 'priority': 4}, {'arrival': 2, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 4, 5, 4, 3, 0, 2, 5, 5, 7, 6, 7, 7, 4, 0, 2, 6, 3, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1767(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 2, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 1, 2, 3, 1, 6, 0, 4, 2, 5, 7, 5, 7, 6, 0, 6, 4, 1, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1768(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 0, 7, 3, 6, 0, 1, 6, 1, 3, 1, 5, 1, 0, 5, 5, 4, 0, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1769(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 3, 6, 5, 5, 7, 0, 1, 6, 4, 5, 5, 4, 1, 5, 1, 2, 1, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1770(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 7, 2, 2, 4, 2, 5, 6, 2, 6, 3, 5, 5, 6, 0, 6, 1, 3, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1771(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 7, 3, 6, 1, 3, 4, 1, 6, 7, 2, 1, 0, 7, 4, 5, 3, 7, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1772(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 5, 4, 4, 0, 2, 5, 1, 7, 7, 2, 1, 5, 7, 4, 3, 0, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1773(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 2, 0, 2, 1, 7, 6, 5, 3, 6, 2, 6, 6, 2, 2, 2, 0, 5, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1774(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 4}, {'arrival': 9, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 3, 7, 3, 3, 4, 5, 1, 6, 0, 4, 7, 7, 2, 6, 2, 7, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1775(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 4}, {'arrival': 4, 'burst': 4, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 2, 2, 2, 1, 0, 0, 5, 4, 6, 5, 2, 3, 7, 3, 6, 4, 4, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1776(self):
        jobs = [{'arrival': 9, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 7, 5, 3, 7, 5, 2, 7, 3, 7, 3, 1, 2, 1, 2, 5, 0, 1, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1777(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 3, 7, 7, 5, 3, 6, 7, 7, 0, 3, 1, 7, 7, 5, 7, 3, 7, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1778(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 7, 4, 6, 5, 5, 6, 4, 1, 7, 4, 5, 4, 6, 6, 0, 6, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1779(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 6, 2, 0, 4, 5, 4, 1, 0, 4, 7, 2, 6, 7, 4, 5, 7, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1780(self):
        jobs = [{'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 2}, {'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 6, 0, 7, 3, 0, 1, 0, 6, 3, 5, 2, 4, 0, 1, 3, 4, 6, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1781(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 0, 2, 0, 1, 6, 7, 0, 0, 2, 0, 3, 1, 3, 0, 5, 1, 2, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1782(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 6, 5, 5, 4, 7, 5, 3, 3, 5, 3, 7, 0, 3, 1, 0, 1, 5, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1783(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 7, 0, 0, 1, 4, 1, 5, 3, 2, 0, 0, 4, 6, 7, 1, 2, 0, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1784(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 0, 3, 0, 4, 7, 3, 7, 2, 7, 6, 2, 6, 0, 5, 7, 4, 0, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1785(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 4}, {'arrival': 4, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 4, 4, 5, 3, 3, 1, 3, 3, 0, 1, 6, 7, 7, 3, 4, 5, 2, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1786(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 4, 0, 5, 3, 0, 0, 2, 5, 1, 7, 1, 2, 3, 7, 3, 2, 4, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1787(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 5, 7, 2, 0, 7, 5, 4, 3, 2, 0, 1, 2, 3, 7, 1, 3, 2, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1788(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 11, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 1, 0, 3, 6, 5, 0, 0, 7, 5, 1, 4, 4, 0, 6, 6, 6, 4, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1789(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 3, 2, 4, 3, 2, 0, 6, 2, 0, 4, 6, 4, 7, 7, 4, 3, 2, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1790(self):
        jobs = [{'arrival': 9, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 5, 5, 2, 6, 7, 0, 2, 4, 5, 2, 2, 6, 2, 6, 0, 1, 7, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1791(self):
        jobs = [{'arrival': 5, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 4, 4, 6, 6, 4, 2, 1, 2, 3, 3, 2, 2, 4, 3, 6, 2, 1, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1792(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 9, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 1, 6, 4, 1, 6, 6, 5, 0, 5, 1, 2, 4, 1, 7, 6, 2, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1793(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 0, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 0, 6, 4, 1, 5, 3, 6, 1, 5, 3, 6, 3, 7, 3, 1, 3, 2, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1794(self):
        jobs = [{'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 3}, {'arrival': 0, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 5, 5, 6, 0, 7, 1, 6, 4, 6, 3, 2, 2, 2, 3, 4, 3, 6, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1795(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 1, 3, 0, 4, 0, 1, 5, 1, 1, 7, 1, 3, 7, 1, 5, 0, 6, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1796(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 2, 2, 2, 4, 6, 2, 6, 6, 0, 1, 3, 2, 1, 1, 1, 1, 2, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1797(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 1, 4, 6, 6, 4, 2, 2, 6, 4, 6, 1, 7, 5, 0, 0, 4, 1, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1798(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 4}, {'arrival': 7, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 0, 1, 4, 1, 2, 3, 7, 5, 4, 4, 7, 3, 7, 7, 7, 7, 7, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1799(self):
        jobs = [{'arrival': 2, 'burst': 1, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 4, 3, 2, 4, 3, 3, 4, 7, 2, 2, 3, 0, 2, 1, 1, 3, 1, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
