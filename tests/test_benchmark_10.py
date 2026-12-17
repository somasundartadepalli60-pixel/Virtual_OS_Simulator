import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_1000(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 6, 3, 0, 7, 3, 2, 1, 4, 2, 4, 1, 0, 5, 0, 4, 4, 1, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1001(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 1, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 4}, {'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 2, 1, 4, 6, 1, 6, 1, 4, 5, 2, 6, 0, 2, 1, 3, 0, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1002(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 2, 'burst': 3, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 2, 4, 7, 4, 1, 7, 4, 1, 1, 6, 1, 1, 6, 5, 2, 6, 1, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1003(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 5, 0, 3, 0, 5, 3, 0, 2, 6, 5, 0, 3, 6, 0, 4, 6, 2, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1004(self):
        jobs = [{'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 0, 2, 2, 1, 5, 6, 4, 0, 1, 6, 1, 7, 0, 4, 0, 3, 0, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1005(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 9, 'priority': 1}, {'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 5, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 4, 0, 5, 7, 1, 4, 3, 1, 4, 1, 7, 3, 6, 5, 0, 4, 4, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1006(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 0}, {'arrival': 3, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 6, 0, 4, 0, 4, 0, 4, 0, 0, 4, 4, 1, 1, 6, 0, 7, 6, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1007(self):
        jobs = [{'arrival': 0, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 4, 4, 3, 0, 5, 5, 1, 3, 0, 0, 7, 1, 7, 6, 4, 6, 4, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1008(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 0}, {'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 2, 1, 3, 6, 5, 1, 1, 2, 3, 5, 3, 3, 1, 7, 7, 4, 5, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1009(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 0}, {'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 0, 3, 3, 1, 7, 2, 1, 5, 7, 0, 2, 5, 2, 2, 7, 3, 6, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1010(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 0, 4, 2, 2, 2, 0, 3, 6, 1, 0, 0, 1, 0, 0, 4, 3, 3, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1011(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 4, 6, 1, 5, 3, 1, 6, 5, 7, 0, 7, 2, 0, 4, 2, 1, 4, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1012(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 6, 0, 6, 7, 1, 7, 3, 6, 7, 5, 2, 3, 6, 2, 7, 4, 3, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1013(self):
        jobs = [{'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 3, 4, 4, 2, 6, 5, 5, 3, 1, 2, 6, 1, 6, 1, 6, 7, 2, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1014(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 3, 2, 5, 5, 3, 2, 3, 0, 4, 7, 7, 5, 6, 1, 0, 5, 2, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1015(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 0, 1, 6, 7, 6, 5, 3, 3, 4, 0, 3, 6, 1, 1, 4, 6, 4, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1016(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 7, 2, 1, 4, 5, 5, 5, 5, 5, 5, 4, 3, 5, 4, 0, 7, 2, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1017(self):
        jobs = [{'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 7, 1, 7, 1, 7, 4, 7, 2, 1, 2, 7, 3, 4, 2, 2, 2, 6, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1018(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 0, 6, 2, 6, 5, 1, 3, 0, 5, 5, 7, 7, 4, 0, 5, 2, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1019(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 6, 6, 4, 4, 3, 4, 1, 5, 6, 0, 2, 7, 4, 7, 7, 0, 1, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1020(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 5, 6, 4, 4, 6, 0, 7, 2, 0, 7, 2, 6, 1, 1, 2, 6, 6, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1021(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 1, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 0, 3, 7, 5, 7, 1, 3, 5, 5, 6, 7, 7, 6, 0, 0, 2, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1022(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 2}, {'arrival': 1, 'burst': 7, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 4, 7, 4, 6, 5, 1, 2, 6, 7, 0, 2, 2, 0, 5, 5, 2, 7, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1023(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 1, 2, 3, 3, 1, 5, 4, 5, 7, 6, 5, 7, 3, 7, 1, 7, 4, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1024(self):
        jobs = [{'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 7, 'priority': 0}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 1, 1, 1, 5, 5, 0, 5, 4, 2, 2, 2, 6, 4, 2, 1, 3, 1, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1025(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 6, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 4, 1, 1, 5, 3, 4, 1, 1, 0, 4, 0, 0, 5, 2, 5, 6, 5, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1026(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 5, 1, 1, 7, 5, 4, 3, 4, 4, 0, 0, 7, 5, 2, 7, 2, 2, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1027(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 0, 4, 5, 4, 7, 0, 6, 1, 1, 1, 4, 4, 0, 7, 5, 6, 7, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1028(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 1, 1, 5, 0, 2, 5, 6, 3, 2, 4, 1, 5, 6, 1, 2, 7, 0, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1029(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 4, 'burst': 6, 'priority': 2}, {'arrival': 6, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 7, 1, 7, 3, 0, 4, 0, 0, 5, 2, 0, 2, 5, 5, 2, 3, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1030(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 7, 2, 3, 0, 2, 2, 0, 4, 5, 6, 4, 6, 0, 5, 6, 3, 0, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1031(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 0, 5, 0, 7, 2, 1, 7, 6, 2, 5, 5, 3, 5, 7, 5, 0, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1032(self):
        jobs = [{'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 4, 0, 0, 4, 4, 4, 1, 5, 0, 6, 0, 3, 6, 2, 2, 0, 5, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1033(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 6, 5, 4, 1, 5, 4, 2, 7, 4, 0, 1, 0, 4, 0, 0, 5, 5, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1034(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 1, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 0, 'burst': 5, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 3, 1, 6, 7, 5, 0, 0, 4, 3, 5, 0, 6, 3, 2, 2, 1, 6, 7, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1035(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 6, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 4, 0, 3, 0, 2, 1, 5, 7, 3, 6, 4, 2, 5, 6, 2, 0, 0, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1036(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 2, 2, 0, 1, 2, 4, 5, 3, 4, 5, 2, 5, 0, 0, 1, 4, 2, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1037(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 3, 2, 0, 2, 4, 0, 1, 5, 6, 0, 4, 4, 0, 6, 6, 3, 2, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1038(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 7, 2, 0, 0, 4, 4, 1, 1, 6, 7, 5, 6, 7, 5, 1, 2, 7, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1039(self):
        jobs = [{'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 0}, {'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 8, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 5, 7, 6, 1, 3, 4, 0, 4, 1, 3, 4, 1, 3, 1, 1, 3, 4, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1040(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 3, 5, 0, 4, 5, 1, 6, 5, 7, 7, 6, 0, 4, 5, 7, 0, 5, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1041(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 4, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 1, 6, 2, 3, 0, 4, 6, 3, 7, 5, 3, 6, 2, 0, 4, 4, 7, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1042(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 2, 5, 2, 7, 4, 0, 1, 5, 4, 6, 7, 3, 3, 3, 7, 1, 2, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1043(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 4, 2, 0, 5, 0, 1, 5, 0, 1, 3, 1, 1, 4, 3, 4, 4, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1044(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 10, 'priority': 0}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 1, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 3, 2, 3, 3, 3, 4, 0, 4, 3, 3, 5, 3, 5, 6, 7, 0, 6, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1045(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 5, 3, 3, 1, 7, 4, 1, 2, 6, 3, 1, 2, 0, 7, 5, 3, 4, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1046(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 1, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 6, 6, 3, 3, 2, 1, 6, 0, 1, 7, 5, 2, 2, 4, 1, 2, 6, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1047(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 3, 2, 1, 1, 1, 1, 5, 7, 4, 1, 5, 1, 2, 7, 4, 4, 6, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1048(self):
        jobs = [{'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 11, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 6, 0, 6, 2, 2, 7, 3, 4, 0, 1, 0, 7, 1, 6, 2, 7, 3, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1049(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 1, 7, 3, 1, 5, 5, 5, 6, 5, 0, 1, 1, 2, 5, 6, 4, 5, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1050(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 1, 1, 7, 6, 7, 6, 5, 5, 5, 3, 5, 6, 7, 5, 7, 2, 4, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1051(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 7, 3, 2, 7, 6, 6, 3, 7, 6, 2, 4, 1, 7, 2, 7, 3, 0, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1052(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 1}, {'arrival': 4, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 4, 6, 4, 4, 6, 6, 2, 4, 5, 2, 1, 6, 2, 4, 0, 7, 3, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1053(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 2, 5, 2, 3, 4, 3, 1, 1, 5, 1, 2, 2, 4, 4, 2, 3, 5, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1054(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 4}, {'arrival': 8, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 7, 4, 0, 3, 3, 2, 2, 5, 6, 6, 5, 1, 0, 7, 3, 4, 7, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1055(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 1, 4, 4, 2, 2, 6, 2, 5, 7, 5, 6, 1, 6, 4, 5, 1, 3, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1056(self):
        jobs = [{'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 1, 7, 1, 3, 6, 7, 7, 0, 0, 5, 0, 4, 0, 3, 0, 6, 2, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1057(self):
        jobs = [{'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 0, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 1, 0, 3, 5, 6, 2, 0, 7, 7, 7, 7, 5, 1, 3, 1, 4, 4, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1058(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 1, 1, 7, 3, 2, 1, 7, 4, 6, 0, 5, 7, 5, 4, 3, 2, 3, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1059(self):
        jobs = [{'arrival': 1, 'burst': 10, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 1, 0, 0, 3, 3, 6, 6, 4, 3, 3, 1, 7, 5, 7, 4, 7, 1, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1060(self):
        jobs = [{'arrival': 3, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 9, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 0, 5, 2, 6, 3, 1, 3, 0, 7, 2, 6, 4, 5, 5, 4, 1, 2, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1061(self):
        jobs = [{'arrival': 5, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 2}, {'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 1, 1, 7, 7, 7, 0, 4, 3, 2, 1, 6, 5, 0, 7, 0, 5, 5, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1062(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 0, 1, 1, 6, 5, 5, 6, 5, 5, 6, 1, 0, 5, 1, 4, 5, 2, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1063(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 4}, {'arrival': 3, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 6, 5, 1, 0, 0, 3, 7, 7, 4, 5, 6, 3, 0, 2, 4, 3, 1, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1064(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 5, 7, 5, 2, 6, 0, 3, 2, 4, 5, 7, 2, 0, 6, 5, 6, 1, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1065(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 3, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 1, 4, 5, 7, 4, 5, 2, 7, 1, 1, 1, 4, 4, 1, 5, 0, 0, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1066(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 5, 6, 2, 0, 3, 0, 0, 5, 0, 5, 0, 6, 2, 2, 1, 7, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1067(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 7, 2, 5, 3, 7, 4, 7, 5, 1, 0, 6, 2, 1, 7, 3, 6, 3, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1068(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 2}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 4, 1, 0, 5, 3, 7, 7, 1, 7, 7, 3, 1, 6, 4, 4, 7, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1069(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 4}, {'arrival': 7, 'burst': 2, 'priority': 0}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 0, 3, 6, 0, 2, 6, 6, 2, 2, 7, 5, 0, 1, 1, 1, 5, 3, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1070(self):
        jobs = [{'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 6, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 1, 7, 3, 1, 2, 0, 6, 1, 7, 1, 5, 0, 5, 7, 6, 0, 1, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1071(self):
        jobs = [{'arrival': 7, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 3, 5, 4, 4, 3, 0, 0, 5, 5, 0, 5, 2, 4, 4, 1, 1, 3, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1072(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 11, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 5, 7, 7, 7, 3, 3, 5, 1, 1, 6, 3, 7, 6, 2, 3, 5, 3, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1073(self):
        jobs = [{'arrival': 0, 'burst': 6, 'priority': 4}, {'arrival': 1, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 3, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 1, 5, 2, 3, 0, 0, 4, 2, 5, 1, 3, 4, 5, 2, 0, 6, 3, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1074(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 3, 5, 7, 3, 1, 7, 2, 7, 5, 7, 1, 2, 5, 4, 2, 1, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1075(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 7, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 5, 3, 0, 6, 5, 4, 3, 4, 2, 6, 5, 2, 3, 5, 1, 7, 2, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1076(self):
        jobs = [{'arrival': 2, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 9, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 4, 5, 3, 0, 5, 0, 1, 3, 2, 5, 0, 3, 4, 0, 1, 6, 4, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1077(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 2}, {'arrival': 5, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 7, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 2}, {'arrival': 8, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 4, 2, 0, 4, 1, 1, 5, 0, 5, 0, 3, 3, 4, 6, 7, 0, 4, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1078(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 6, 4, 3, 3, 6, 4, 2, 1, 6, 4, 7, 1, 5, 0, 1, 5, 1, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1079(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 3}, {'arrival': 5, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 0, 1, 1, 4, 1, 4, 3, 5, 0, 5, 3, 6, 2, 2, 4, 6, 2, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1080(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 3}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 2, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 3, 1, 3, 1, 5, 2, 0, 5, 7, 6, 4, 7, 6, 6, 4, 4, 0, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1081(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 0, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 4, 2, 6, 3, 6, 4, 4, 0, 5, 1, 0, 1, 4, 4, 5, 4, 4, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1082(self):
        jobs = [{'arrival': 8, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 2, 7, 1, 7, 4, 5, 1, 1, 2, 4, 5, 4, 5, 0, 3, 4, 0, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1083(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 4, 6, 7, 7, 1, 5, 1, 7, 3, 3, 7, 2, 1, 6, 6, 1, 0, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1084(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 9, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 3, 5, 6, 1, 7, 3, 4, 2, 5, 2, 3, 7, 3, 1, 1, 6, 1, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1085(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 3, 3, 7, 4, 2, 1, 1, 2, 7, 2, 0, 6, 3, 2, 6, 1, 6, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1086(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 5, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 2, 7, 1, 1, 3, 4, 0, 4, 6, 2, 5, 5, 0, 4, 5, 6, 7, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1087(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 7, 2, 3, 2, 6, 6, 2, 6, 7, 4, 3, 3, 0, 6, 6, 5, 1, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1088(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 11, 'priority': 2}, {'arrival': 5, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 7, 3, 5, 6, 2, 7, 7, 7, 1, 2, 4, 4, 1, 6, 0, 2, 0, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1089(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 2, 0, 1, 0, 0, 3, 6, 1, 0, 3, 7, 1, 0, 0, 2, 3, 6, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1090(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 3, 5, 2, 4, 0, 1, 4, 5, 1, 1, 2, 6, 4, 7, 7, 2, 5, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1091(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 0, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 7, 4, 2, 0, 5, 1, 5, 4, 2, 4, 7, 2, 0, 5, 1, 1, 1, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1092(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 5, 3, 0, 6, 1, 2, 4, 5, 4, 6, 4, 4, 5, 4, 1, 3, 5, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1093(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 4}, {'arrival': 8, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 7, 5, 2, 2, 4, 3, 5, 3, 5, 4, 4, 0, 6, 0, 2, 5, 2, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1094(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 5, 2, 2, 2, 0, 1, 1, 4, 0, 2, 1, 1, 0, 6, 7, 7, 3, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1095(self):
        jobs = [{'arrival': 3, 'burst': 2, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 7, 2, 5, 3, 3, 1, 3, 3, 4, 3, 6, 7, 7, 5, 5, 3, 1, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1096(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 0}, {'arrival': 4, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 1, 0, 0, 4, 4, 5, 1, 7, 3, 7, 7, 3, 4, 2, 5, 7, 2, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1097(self):
        jobs = [{'arrival': 1, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 5, 1, 0, 6, 3, 1, 2, 5, 1, 5, 7, 6, 4, 2, 6, 3, 1, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1098(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 4, 3, 5, 1, 5, 2, 7, 2, 6, 4, 6, 3, 5, 0, 3, 1, 6, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_1099(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 5, 'priority': 2}, {'arrival': 6, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 2, 5, 3, 4, 2, 5, 3, 7, 7, 2, 5, 1, 4, 0, 2, 0, 5, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
