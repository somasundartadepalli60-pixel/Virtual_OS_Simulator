import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_4300(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 1, 2, 5, 3, 7, 5, 5, 3, 5, 1, 3, 6, 2, 4, 2, 4, 5, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4301(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 4, 'burst': 6, 'priority': 2}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 7, 'burst': 3, 'priority': 0}, {'arrival': 0, 'burst': 5, 'priority': 4}, {'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 6, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 2, 1, 3, 6, 7, 5, 4, 0, 1, 2, 6, 2, 7, 4, 3, 0, 5, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4302(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 6, 0, 2, 6, 2, 4, 0, 7, 7, 3, 4, 4, 6, 1, 3, 2, 0, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4303(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 3}, {'arrival': 7, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 5, 5, 5, 2, 0, 0, 1, 3, 2, 4, 6, 7, 2, 3, 6, 3, 2, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4304(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 3, 4, 6, 3, 7, 1, 5, 0, 7, 6, 0, 1, 5, 4, 0, 1, 1, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4305(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 7, 4, 1, 1, 7, 2, 6, 6, 5, 3, 1, 1, 6, 2, 5, 0, 5, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4306(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 0, 'burst': 6, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 4, 7, 0, 5, 2, 6, 7, 7, 7, 4, 2, 7, 7, 6, 4, 0, 2, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4307(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 2, 1, 5, 4, 0, 3, 0, 6, 3, 5, 0, 2, 3, 5, 6, 2, 2, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4308(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 3, 6, 3, 3, 3, 6, 1, 1, 2, 1, 6, 1, 7, 2, 4, 4, 0, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4309(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 7, 3, 0, 1, 4, 1, 5, 4, 0, 2, 4, 2, 1, 3, 4, 7, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4310(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 5, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 7, 5, 7, 2, 4, 5, 3, 5, 5, 0, 3, 5, 2, 5, 6, 4, 1, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4311(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 2, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 4, 3, 0, 7, 3, 2, 2, 4, 0, 4, 4, 6, 7, 6, 6, 5, 7, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4312(self):
        jobs = [{'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 3, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 6, 'burst': 11, 'priority': 0}, {'arrival': 8, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 2, 6, 1, 6, 1, 2, 1, 1, 7, 2, 0, 3, 4, 4, 5, 2, 4, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4313(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 4, 3, 4, 4, 3, 4, 4, 1, 3, 0, 0, 1, 2, 0, 5, 2, 0, 4, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4314(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 3, 0, 7, 2, 4, 1, 0, 0, 1, 0, 4, 6, 4, 7, 6, 2, 3, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4315(self):
        jobs = [{'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 0, 7, 5, 6, 2, 3, 6, 0, 2, 7, 1, 5, 0, 0, 1, 2, 0, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4316(self):
        jobs = [{'arrival': 2, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 1, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 5, 4, 6, 6, 3, 5, 0, 6, 5, 6, 6, 7, 7, 7, 3, 0, 4, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4317(self):
        jobs = [{'arrival': 7, 'burst': 10, 'priority': 1}, {'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 2, 1, 7, 7, 2, 6, 0, 7, 4, 0, 0, 0, 2, 3, 6, 5, 6, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4318(self):
        jobs = [{'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 5, 6, 7, 5, 5, 7, 3, 2, 6, 6, 4, 2, 6, 1, 1, 1, 0, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4319(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 1, 'burst': 1, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 2}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 7, 3, 3, 2, 0, 3, 2, 2, 0, 1, 2, 3, 1, 7, 1, 2, 1, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4320(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 4, 4, 0, 2, 5, 1, 6, 4, 2, 5, 0, 2, 7, 4, 2, 3, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4321(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 6, 3, 6, 6, 7, 2, 7, 0, 1, 2, 7, 3, 4, 3, 5, 6, 3, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4322(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 4, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 3, 1, 2, 7, 0, 5, 7, 3, 1, 3, 1, 7, 0, 7, 6, 2, 5, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4323(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 0}, {'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 5, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 1, 3, 0, 0, 1, 1, 5, 0, 6, 5, 0, 4, 5, 4, 1, 5, 6, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4324(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 6, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 6, 7, 4, 4, 1, 1, 4, 4, 4, 1, 1, 4, 7, 2, 6, 5, 3, 6, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4325(self):
        jobs = [{'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 0, 4, 5, 2, 6, 4, 1, 5, 6, 2, 0, 5, 2, 2, 6, 0, 3, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4326(self):
        jobs = [{'arrival': 9, 'burst': 3, 'priority': 0}, {'arrival': 8, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 7, 5, 2, 2, 2, 7, 2, 4, 7, 1, 3, 3, 0, 4, 5, 3, 6, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4327(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 7, 6, 0, 4, 5, 3, 7, 0, 3, 6, 2, 3, 2, 6, 2, 3, 4, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4328(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 7, 'burst': 11, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 6, 0, 3, 2, 1, 0, 4, 4, 7, 5, 6, 6, 6, 1, 6, 7, 2, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4329(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 7, 2, 0, 5, 6, 5, 6, 7, 1, 0, 1, 0, 3, 4, 4, 3, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4330(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 6, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 1, 'priority': 0}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 9, 'burst': 5, 'priority': 2}, {'arrival': 2, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 4, 6, 5, 7, 6, 1, 6, 3, 7, 6, 4, 7, 6, 3, 4, 7, 5, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4331(self):
        jobs = [{'arrival': 1, 'burst': 11, 'priority': 4}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 6, 4, 6, 0, 5, 1, 3, 6, 0, 2, 7, 6, 7, 2, 6, 6, 1, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4332(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 2, 7, 2, 1, 0, 7, 5, 3, 7, 0, 0, 2, 7, 0, 2, 1, 7, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4333(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 3}, {'arrival': 9, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 3, 5, 2, 4, 3, 3, 7, 4, 3, 3, 7, 2, 2, 0, 4, 6, 3, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4334(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 0, 5, 5, 5, 3, 6, 1, 4, 5, 3, 3, 3, 5, 7, 7, 4, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4335(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 1, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 5, 0, 4, 0, 1, 2, 0, 4, 5, 2, 5, 3, 5, 2, 5, 3, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4336(self):
        jobs = [{'arrival': 4, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 0}, {'arrival': 3, 'burst': 7, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 6, 3, 6, 3, 5, 6, 6, 0, 1, 6, 5, 6, 0, 0, 6, 2, 4, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4337(self):
        jobs = [{'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 7, 7, 7, 5, 7, 3, 4, 3, 1, 1, 6, 1, 5, 1, 6, 0, 0, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4338(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 9, 'burst': 4, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 1, 4, 4, 3, 4, 6, 4, 0, 1, 1, 1, 2, 3, 4, 5, 4, 4, 7, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4339(self):
        jobs = [{'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 0, 'burst': 7, 'priority': 2}, {'arrival': 5, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 5, 7, 5, 6, 5, 1, 1, 1, 4, 0, 5, 1, 1, 7, 0, 6, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4340(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 1, 7, 7, 5, 4, 3, 6, 5, 6, 4, 5, 7, 4, 3, 0, 6, 5, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4341(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 3, 'priority': 3}, {'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 0, 5, 2, 6, 5, 1, 4, 0, 1, 6, 2, 5, 3, 2, 3, 1, 5, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4342(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 4, 5, 5, 4, 5, 4, 5, 2, 1, 1, 1, 7, 6, 4, 6, 1, 6, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4343(self):
        jobs = [{'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 1}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 6, 3, 6, 1, 7, 6, 0, 5, 0, 1, 7, 7, 2, 5, 6, 2, 0, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4344(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 5, 'burst': 4, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 7, 6, 2, 1, 0, 7, 7, 4, 0, 7, 4, 5, 7, 5, 0, 5, 7, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4345(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 2, 3, 2, 3, 1, 7, 0, 1, 0, 5, 1, 2, 5, 3, 2, 1, 6, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4346(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 7, 2, 0, 0, 0, 6, 3, 0, 2, 4, 6, 5, 5, 5, 0, 2, 0, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4347(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 2, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 11, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 6, 7, 6, 1, 1, 3, 0, 3, 7, 6, 2, 1, 5, 2, 6, 3, 5, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4348(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 1}, {'arrival': 2, 'burst': 6, 'priority': 2}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 4, 6, 1, 3, 7, 0, 0, 6, 5, 2, 0, 2, 2, 7, 3, 0, 5, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4349(self):
        jobs = [{'arrival': 8, 'burst': 5, 'priority': 3}, {'arrival': 1, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 5, 'burst': 10, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 0, 4, 1, 3, 7, 7, 5, 4, 1, 1, 5, 7, 7, 7, 6, 0, 6, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4350(self):
        jobs = [{'arrival': 9, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 0}, {'arrival': 7, 'burst': 10, 'priority': 4}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 0, 3, 6, 4, 2, 7, 3, 1, 6, 7, 1, 6, 4, 6, 2, 5, 2, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4351(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 2, 'burst': 11, 'priority': 2}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 6, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 0, 0, 4, 2, 5, 4, 6, 2, 7, 1, 2, 5, 7, 4, 5, 1, 2, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4352(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 6, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 7, 5, 2, 3, 3, 0, 4, 7, 2, 6, 5, 7, 0, 0, 0, 4, 5, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4353(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 3}, {'arrival': 3, 'burst': 10, 'priority': 1}, {'arrival': 6, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 1, 2, 2, 6, 5, 4, 1, 6, 7, 1, 6, 4, 3, 4, 3, 5, 5, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4354(self):
        jobs = [{'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 11, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 0, 7, 5, 3, 5, 0, 2, 6, 4, 6, 6, 3, 0, 0, 1, 1, 1, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4355(self):
        jobs = [{'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 7, 1, 5, 4, 0, 1, 1, 6, 4, 6, 3, 6, 3, 6, 4, 4, 0, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4356(self):
        jobs = [{'arrival': 0, 'burst': 10, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 2}, {'arrival': 5, 'burst': 6, 'priority': 0}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 7, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 0, 4, 0, 3, 2, 3, 1, 0, 1, 7, 0, 0, 7, 5, 0, 0, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4357(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 3}, {'arrival': 0, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 2, 0, 1, 4, 1, 2, 0, 7, 7, 5, 1, 6, 4, 2, 7, 6, 4, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4358(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 8, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 1, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 4}, {'arrival': 5, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 7, 3, 0, 3, 6, 1, 2, 4, 3, 2, 3, 7, 6, 2, 4, 3, 6, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4359(self):
        jobs = [{'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 0, 4, 4, 5, 4, 1, 7, 2, 0, 1, 0, 1, 6, 2, 6, 7, 7, 3, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4360(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 4, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 3, 6, 3, 3, 5, 6, 2, 3, 1, 7, 4, 2, 2, 6, 4, 5, 1, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4361(self):
        jobs = [{'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 9, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 1, 3, 6, 5, 3, 6, 7, 1, 0, 7, 1, 2, 3, 5, 1, 0, 3, 7, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4362(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 3}, {'arrival': 5, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 5, 6, 7, 4, 3, 2, 7, 0, 3, 5, 3, 4, 5, 6, 0, 2, 0, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4363(self):
        jobs = [{'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 3, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 2, 5, 4, 1, 7, 5, 2, 0, 3, 1, 7, 5, 0, 6, 6, 7, 6, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4364(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 5, 'priority': 2}, {'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 7, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 8, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 4, 3, 4, 2, 4, 6, 5, 3, 6, 3, 5, 6, 0, 3, 4, 7, 2, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4365(self):
        jobs = [{'arrival': 1, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 8, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 6, 0, 2, 2, 3, 6, 4, 2, 0, 7, 2, 3, 7, 2, 1, 7, 7, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4366(self):
        jobs = [{'arrival': 2, 'burst': 7, 'priority': 1}, {'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 5, 0, 5, 3, 1, 6, 6, 2, 6, 2, 4, 4, 7, 7, 6, 3, 4, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4367(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 2, 'burst': 2, 'priority': 0}, {'arrival': 1, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 6, 5, 5, 3, 5, 3, 1, 3, 5, 1, 6, 2, 6, 6, 6, 5, 2, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4368(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 7, 1, 1, 1, 7, 7, 7, 5, 4, 6, 3, 4, 7, 2, 5, 7, 6, 1, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4369(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 11, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 8, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 5, 3, 0, 4, 7, 2, 3, 6, 3, 2, 3, 3, 3, 7, 7, 1, 2, 3, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4370(self):
        jobs = [{'arrival': 6, 'burst': 4, 'priority': 3}, {'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 3, 5, 7, 3, 4, 3, 5, 5, 7, 3, 4, 3, 6, 1, 5, 1, 5, 3, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4371(self):
        jobs = [{'arrival': 6, 'burst': 6, 'priority': 1}, {'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 8, 'priority': 0}, {'arrival': 8, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 4, 0, 1, 7, 3, 3, 6, 3, 1, 2, 3, 7, 1, 7, 4, 6, 5, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4372(self):
        jobs = [{'arrival': 1, 'burst': 10, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 4, 3, 7, 5, 4, 4, 7, 2, 0, 5, 3, 1, 3, 4, 0, 3, 6, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4373(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 2, 4, 5, 4, 4, 7, 5, 0, 6, 3, 0, 3, 2, 2, 0, 4, 5, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4374(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 4, 3, 3, 5, 2, 4, 1, 3, 2, 3, 4, 4, 3, 5, 1, 6, 5, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4375(self):
        jobs = [{'arrival': 5, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 10, 'priority': 4}, {'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 1, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 4, 4, 0, 2, 1, 0, 3, 4, 2, 0, 4, 7, 5, 3, 5, 5, 6, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4376(self):
        jobs = [{'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 6, 'burst': 4, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 1, 'burst': 2, 'priority': 4}, {'arrival': 7, 'burst': 6, 'priority': 0}, {'arrival': 0, 'burst': 1, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 0, 4, 0, 6, 0, 3, 7, 7, 1, 4, 7, 6, 6, 5, 5, 1, 1, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4377(self):
        jobs = [{'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 9, 'priority': 0}, {'arrival': 1, 'burst': 5, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 0, 4, 7, 7, 0, 5, 7, 3, 6, 0, 3, 7, 3, 7, 6, 1, 2, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4378(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 2, 1, 6, 2, 4, 5, 6, 4, 5, 5, 2, 2, 6, 2, 0, 2, 2, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4379(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 6, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 7, 0, 5, 4, 1, 3, 6, 3, 0, 6, 3, 6, 6, 3, 7, 3, 7, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4380(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 3, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 7, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 6, 1, 1, 5, 7, 5, 5, 0, 0, 6, 4, 7, 6, 5, 2, 7, 6, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4381(self):
        jobs = [{'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 4}, {'arrival': 2, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 0, 0, 3, 1, 4, 4, 3, 7, 7, 2, 0, 5, 4, 6, 3, 2, 7, 3]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4382(self):
        jobs = [{'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 4}, {'arrival': 3, 'burst': 9, 'priority': 3}, {'arrival': 8, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 4, 4, 0, 1, 1, 1, 7, 0, 5, 2, 5, 4, 4, 4, 3, 7, 2, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4383(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 4}, {'arrival': 9, 'burst': 10, 'priority': 2}, {'arrival': 4, 'burst': 11, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 5, 5, 2, 2, 1, 6, 4, 3, 2, 0, 7, 2, 1, 3, 4, 5, 2, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4384(self):
        jobs = [{'arrival': 5, 'burst': 5, 'priority': 3}, {'arrival': 9, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 3, 4, 3, 2, 5, 4, 3, 2, 3, 6, 3, 0, 7, 4, 6, 6, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4385(self):
        jobs = [{'arrival': 6, 'burst': 7, 'priority': 4}, {'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 4, 6, 4, 6, 4, 3, 0, 7, 1, 3, 2, 3, 7, 1, 3, 1, 0, 0, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4386(self):
        jobs = [{'arrival': 9, 'burst': 8, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 0}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 1, 5, 4, 1, 4, 7, 0, 7, 1, 6, 5, 1, 3, 0, 1, 5, 1, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4387(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 0, 'burst': 2, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 7, 0, 6, 6, 3, 7, 0, 2, 1, 5, 1, 2, 5, 3, 6, 2, 3, 0, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4388(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 7, 7, 6, 6, 7, 5, 2, 4, 6, 6, 5, 5, 4, 2, 6, 1, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4389(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 8, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 8, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 0, 4, 2, 6, 4, 6, 5, 6, 0, 2, 6, 2, 1, 0, 3, 0, 1, 4]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4390(self):
        jobs = [{'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 8, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 2, 3, 6, 2, 1, 4, 0, 3, 2, 3, 2, 7, 0, 1, 4, 6, 5, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4391(self):
        jobs = [{'arrival': 1, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 5, 'priority': 1}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 11, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 5, 7, 4, 0, 5, 5, 2, 3, 0, 6, 4, 7, 7, 7, 7, 7, 0, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4392(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 0, 'burst': 10, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 6, 0, 0, 1, 7, 2, 3, 4, 1, 7, 6, 2, 0, 7, 0, 3, 3, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4393(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 2}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 1}, {'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 6, 'burst': 11, 'priority': 3}, {'arrival': 3, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 7, 3, 2, 1, 0, 6, 7, 1, 1, 5, 5, 3, 4, 1, 0, 2, 1, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4394(self):
        jobs = [{'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 8, 'burst': 4, 'priority': 1}, {'arrival': 7, 'burst': 2, 'priority': 0}, {'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 4, 2, 3, 5, 0, 7, 3, 0, 2, 1, 5, 4, 2, 5, 0, 4, 4, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4395(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 2, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 4, 2, 5, 3, 4, 2, 3, 6, 7, 6, 1, 3, 5, 5, 7, 0, 2, 7, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4396(self):
        jobs = [{'arrival': 1, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 1}, {'arrival': 4, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 2, 5, 1, 3, 5, 6, 4, 2, 3, 2, 1, 6, 3, 7, 0, 6, 2, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4397(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 4}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 1, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 1, 1, 1, 3, 5, 5, 2, 6, 0, 5, 7, 3, 7, 1, 7, 7, 7, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4398(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 2}, {'arrival': 9, 'burst': 6, 'priority': 2}, {'arrival': 4, 'burst': 9, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 1, 5, 5, 7, 3, 6, 7, 1, 6, 2, 5, 1, 7, 1, 2, 1, 0, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_4399(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 0}, {'arrival': 3, 'burst': 4, 'priority': 4}, {'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 7, 1, 0, 4, 2, 6, 1, 6, 2, 5, 2, 3, 7, 4, 4, 7, 3, 1]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
