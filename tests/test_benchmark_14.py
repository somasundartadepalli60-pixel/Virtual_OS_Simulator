import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_1400(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 3, 0, 6, 5, 3, 0, 3, 1, 7, 6, 2, 3, 0, 4, 4, 0, 4, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1401(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 7, 1, 1, 6, 6, 5, 7, 1, 6, 1, 6, 7, 1, 0, 1, 2, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1402(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 5, 2, 7, 6, 2, 2, 2, 6, 1, 0, 6, 6, 2, 6, 3, 1, 5, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1403(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 2, 7, 0, 0, 5, 5, 3, 4, 4, 0, 1, 7, 3, 2, 7, 6, 0, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1404(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 2, 'priority': 0}, {'arrival': 4, 'burst': 5, 'priority': 3}, {'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 6, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 1, 3, 7, 1, 5, 2, 2, 2, 0, 7, 4, 1, 3, 5, 4, 0, 4, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1405(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 4, 1, 0, 2, 1, 1, 5, 3, 0, 1, 6, 1, 0, 0, 3, 7, 5, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1406(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 6, 6, 5, 7, 0, 4, 1, 7, 0, 5, 6, 5, 7, 4, 7, 2, 3, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1407(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 4, 3, 2, 4, 3, 5, 4, 3, 6, 5, 0, 5, 2, 4, 0, 4, 5, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1408(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 5, 4, 0, 4, 0, 7, 3, 5, 2, 0, 6, 1, 3, 4, 3, 7, 4, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1409(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 5, 6, 6, 7, 4, 4, 7, 3, 1, 7, 6, 5, 4, 0, 1, 7, 0, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1410(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 1, 1, 3, 5, 4, 1, 5, 4, 7, 0, 2, 4, 4, 0, 5, 1, 5, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1411(self):
        jobs = [{'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 6, 7, 0, 3, 1, 5, 6, 4, 1, 0, 7, 0, 1, 6, 6, 1, 0, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1412(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 2, 3, 5, 5, 0, 6, 7, 6, 6, 1, 3, 3, 3, 4, 0, 0, 5, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1413(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 4, 5, 7, 0, 5, 2, 6, 0, 5, 2, 7, 6, 6, 3, 4, 5, 6, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1414(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 7, 3, 2, 6, 3, 3, 1, 1, 2, 6, 0, 0, 3, 2, 5, 0, 1, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1415(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 8, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 5, 5, 3, 7, 6, 2, 2, 1, 0, 2, 6, 1, 6, 6, 7, 1, 7, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1416(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 0, 6, 1, 2, 0, 1, 2, 3, 3, 7, 0, 3, 2, 1, 5, 5, 1, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1417(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 0, 0, 0, 6, 7, 7, 6, 3, 3, 2, 2, 3, 1, 4, 3, 6, 1, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1418(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 2, 5, 6, 5, 6, 3, 0, 1, 7, 6, 2, 0, 7, 1, 3, 2, 3, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1419(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 6, 5, 7, 1, 7, 2, 4, 2, 4, 3, 2, 1, 0, 1, 1, 3, 5, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1420(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 7, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 7, 7, 3, 3, 2, 2, 7, 2, 0, 5, 3, 6, 3, 6, 2, 1, 6, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1421(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 3, 0, 4, 3, 1, 2, 2, 5, 3, 7, 6, 0, 6, 5, 6, 4, 6, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1422(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 6, 6, 7, 2, 5, 5, 3, 2, 6, 1, 5, 7, 7, 0, 4, 4, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1423(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 11, 'priority': 4}, {'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 2, 5, 4, 1, 3, 6, 1, 5, 5, 0, 2, 2, 4, 1, 3, 4, 6, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1424(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 1, 3, 4, 7, 7, 2, 7, 7, 3, 4, 4, 6, 7, 6, 1, 6, 7, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1425(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 0, 2, 2, 1, 5, 3, 7, 5, 1, 0, 5, 3, 2, 6, 3, 1, 5, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1426(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 0, 4, 5, 0, 0, 1, 1, 4, 4, 4, 7, 6, 7, 7, 6, 0, 7, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1427(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 2}, {'arrival': 0, 'burst': 10, 'priority': 4}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 3, 7, 1, 3, 1, 0, 3, 5, 1, 6, 6, 1, 1, 0, 3, 1, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1428(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 3, 4, 5, 6, 1, 5, 5, 1, 3, 0, 4, 3, 6, 1, 6, 7, 1, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1429(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 0, 6, 7, 5, 2, 4, 2, 0, 6, 5, 5, 1, 3, 3, 0, 5, 7, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1430(self):
        jobs = [{'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 6, 6, 3, 5, 7, 4, 4, 3, 5, 3, 3, 0, 3, 7, 5, 1, 7, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1431(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 1}, {'arrival': 2, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 4, 6, 3, 4, 0, 2, 0, 6, 3, 4, 0, 1, 4, 7, 3, 2, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1432(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 6, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 0, 2, 2, 2, 6, 7, 2, 5, 1, 0, 0, 7, 2, 0, 4, 0, 2, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1433(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 1, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 0, 3, 1, 4, 2, 4, 7, 6, 2, 5, 3, 7, 2, 4, 3, 6, 6, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1434(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 7, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 5, 0, 7, 2, 7, 1, 6, 3, 2, 1, 1, 1, 1, 3, 6, 6, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1435(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 5, 2, 1, 5, 1, 2, 7, 7, 6, 7, 2, 4, 0, 0, 0, 7, 2, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1436(self):
        jobs = [{'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 6, 3, 7, 6, 7, 4, 0, 3, 1, 1, 1, 1, 6, 2, 3, 0, 3, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1437(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 2}, {'arrival': 7, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 6, 1, 6, 6, 2, 3, 2, 6, 1, 1, 7, 1, 6, 4, 2, 4, 6, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1438(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 6, 6, 3, 0, 0, 4, 5, 5, 0, 1, 6, 1, 0, 0, 3, 6, 1, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1439(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 5, 'burst': 9, 'priority': 4}, {'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 5, 0, 1, 7, 2, 0, 0, 0, 6, 1, 5, 2, 7, 2, 0, 3, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1440(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 0, 3, 5, 5, 0, 6, 2, 4, 5, 4, 7, 5, 6, 5, 6, 4, 1, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1441(self):
        jobs = [{'arrival': 9, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 5, 4, 5, 1, 7, 3, 4, 7, 4, 3, 0, 0, 0, 6, 6, 3, 6, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1442(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 6, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 8, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 4, 3, 3, 2, 7, 7, 7, 3, 4, 3, 4, 0, 5, 1, 6, 3, 0, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1443(self):
        jobs = [{'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 7, 'burst': 6, 'priority': 1}, {'arrival': 4, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 1, 0, 1, 0, 1, 2, 1, 4, 7, 4, 3, 5, 7, 6, 4, 1, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1444(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 0, 2, 7, 3, 5, 7, 0, 0, 2, 3, 4, 3, 1, 6, 5, 2, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1445(self):
        jobs = [{'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 4, 2, 0, 7, 0, 7, 0, 7, 1, 1, 5, 6, 4, 5, 1, 7, 3, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1446(self):
        jobs = [{'arrival': 1, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 7, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 0, 3, 5, 4, 0, 2, 0, 3, 0, 6, 2, 3, 4, 0, 2, 4, 1, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1447(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 6, 3, 0, 2, 7, 6, 3, 1, 0, 4, 4, 5, 5, 7, 0, 3, 0, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1448(self):
        jobs = [{'arrival': 3, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 1, 'burst': 11, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 2, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 7, 7, 4, 0, 2, 2, 4, 3, 7, 6, 2, 1, 4, 0, 2, 1, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1449(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 1, 5, 6, 6, 3, 5, 7, 3, 5, 0, 5, 6, 0, 7, 5, 0, 2, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1450(self):
        jobs = [{'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 7, 3, 3, 4, 0, 1, 5, 4, 6, 5, 1, 2, 2, 0, 0, 4, 1, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1451(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 5, 2, 7, 0, 2, 7, 0, 6, 7, 3, 4, 6, 2, 7, 5, 1, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1452(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 1, 0, 0, 3, 3, 6, 7, 0, 5, 1, 4, 7, 2, 2, 0, 0, 7, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1453(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 0, 6, 7, 6, 2, 0, 7, 5, 0, 1, 7, 6, 1, 3, 4, 5, 1, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1454(self):
        jobs = [{'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 2}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 1, 1, 4, 7, 2, 7, 2, 4, 4, 5, 0, 6, 4, 7, 7, 1, 4, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1455(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 6, 3, 0, 1, 4, 3, 6, 7, 2, 4, 6, 0, 5, 7, 1, 6, 4, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1456(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 3, 2, 3, 6, 0, 1, 1, 0, 4, 2, 5, 4, 2, 6, 1, 3, 0, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1457(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 1, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 3, 2, 3, 1, 2, 2, 6, 5, 2, 4, 2, 5, 7, 2, 2, 5, 2, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1458(self):
        jobs = [{'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 2, 1, 2, 0, 6, 7, 2, 5, 6, 6, 0, 4, 2, 6, 4, 1, 3, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1459(self):
        jobs = [{'arrival': 1, 'burst': 8, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 1, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 7, 4, 2, 2, 0, 3, 0, 4, 2, 6, 6, 4, 2, 0, 7, 7, 7, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1460(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 4, 4, 6, 2, 3, 0, 4, 7, 6, 3, 6, 2, 7, 3, 2, 3, 3, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1461(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 6, 2, 1, 1, 0, 0, 7, 1, 0, 6, 2, 0, 1, 5, 7, 4, 7, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1462(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 6, 5, 2, 4, 6, 6, 0, 7, 1, 5, 6, 2, 5, 1, 0, 3, 0, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1463(self):
        jobs = [{'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 9, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 0, 2, 7, 3, 3, 6, 0, 2, 7, 6, 7, 5, 2, 1, 0, 0, 6, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1464(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 11, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 1, 5, 1, 5, 1, 5, 0, 6, 3, 4, 4, 2, 5, 2, 2, 3, 7, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1465(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 7, 0, 0, 3, 7, 7, 0, 2, 2, 6, 1, 7, 6, 7, 2, 5, 3, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1466(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 6, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 5, 1, 7, 1, 5, 6, 5, 4, 7, 4, 0, 3, 6, 1, 5, 6, 3, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1467(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 7, 2, 2, 0, 0, 0, 5, 2, 7, 7, 4, 6, 7, 0, 4, 1, 0, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1468(self):
        jobs = [{'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 3, 5, 6, 2, 4, 7, 3, 1, 2, 2, 6, 6, 3, 1, 6, 5, 0, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1469(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 1, 5, 5, 7, 1, 3, 0, 7, 6, 3, 7, 4, 2, 7, 6, 7, 3, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1470(self):
        jobs = [{'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 9, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 0, 7, 7, 2, 0, 3, 5, 4, 4, 6, 1, 6, 2, 6, 2, 7, 5, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1471(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 6, 0, 6, 5, 7, 4, 3, 0, 0, 2, 6, 6, 2, 4, 2, 7, 4, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1472(self):
        jobs = [{'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 0, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 3, 1, 3, 3, 7, 5, 0, 1, 0, 1, 3, 7, 1, 7, 5, 1, 2, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1473(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 2, 0, 3, 4, 3, 0, 0, 7, 7, 7, 1, 7, 6, 5, 5, 0, 3, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1474(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 6, 3, 2, 1, 4, 1, 1, 3, 0, 1, 4, 0, 1, 5, 1, 7, 5, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1475(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 7, 2, 1, 2, 4, 3, 5, 4, 7, 7, 1, 6, 4, 1, 1, 7, 4, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1476(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 1, 2, 0, 2, 5, 7, 3, 4, 1, 3, 1, 3, 4, 2, 4, 5, 4, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1477(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 1, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 1, 3, 5, 5, 3, 0, 2, 4, 2, 4, 1, 6, 5, 3, 6, 4, 7, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1478(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 0, 6, 4, 0, 3, 3, 5, 2, 4, 5, 3, 5, 4, 7, 3, 2, 2, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1479(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 2}, {'arrival': 0, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 2, 3, 0, 1, 7, 7, 7, 7, 5, 2, 3, 0, 2, 4, 4, 3, 5, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1480(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 1}, {'arrival': 4, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 2, 5, 2, 4, 4, 5, 6, 2, 2, 7, 6, 1, 4, 5, 0, 4, 4, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1481(self):
        jobs = [{'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 1, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 0, 5, 3, 4, 7, 5, 0, 0, 2, 2, 7, 7, 5, 0, 2, 4, 2, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1482(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 5, 0, 1, 5, 1, 1, 7, 7, 6, 0, 4, 1, 1, 2, 7, 4, 2, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1483(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 4, 7, 3, 4, 2, 4, 5, 3, 6, 0, 2, 3, 7, 5, 0, 1, 0, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1484(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 3, 4, 5, 0, 5, 0, 3, 7, 6, 3, 6, 5, 6, 6, 7, 6, 1, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1485(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 0, 0, 0, 5, 2, 4, 7, 6, 5, 0, 0, 7, 3, 4, 7, 1, 1, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1486(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 2, 6, 5, 2, 2, 1, 0, 3, 5, 2, 1, 2, 1, 0, 0, 0, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1487(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 10, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 5, 7, 0, 1, 3, 3, 5, 6, 6, 4, 7, 2, 3, 2, 5, 2, 1, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1488(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 7, 5, 3, 4, 7, 2, 7, 2, 3, 1, 3, 3, 5, 3, 7, 3, 1, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1489(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 3, 0, 7, 7, 3, 3, 4, 5, 0, 6, 1, 3, 2, 4, 7, 7, 6, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1490(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 4, 1, 4, 1, 4, 4, 2, 5, 5, 5, 5, 1, 3, 7, 6, 6, 1, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1491(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 7, 1, 7, 4, 1, 6, 4, 1, 2, 1, 2, 4, 0, 7, 5, 5, 6, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1492(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 2, 4, 7, 0, 7, 0, 2, 6, 5, 4, 7, 6, 4, 1, 6, 0, 6, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1493(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 0, 4, 1, 0, 6, 0, 1, 7, 5, 2, 7, 6, 2, 3, 6, 3, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1494(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 7, 0, 2, 2, 1, 0, 4, 4, 6, 0, 5, 0, 0, 4, 5, 7, 6, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1495(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 5, 2, 1, 6, 7, 7, 0, 5, 2, 7, 0, 5, 3, 6, 0, 0, 3, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1496(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 3, 'burst': 3, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 2, 3, 4, 3, 6, 2, 0, 6, 5, 0, 0, 7, 2, 2, 1, 7, 1, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1497(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 5, 5, 5, 6, 0, 7, 5, 5, 3, 2, 5, 6, 3, 7, 1, 5, 5, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1498(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 2, 2, 1, 0, 5, 4, 0, 1, 1, 7, 1, 1, 6, 4, 2, 5, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1499(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 7, 7, 5, 4, 2, 3, 2, 1, 7, 2, 2, 1, 5, 0, 2, 1, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
