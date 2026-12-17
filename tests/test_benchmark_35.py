import unittest
from engine import schedule, paging, banker, deadlock

class Benchmarks(unittest.TestCase):

    def test_scenario_3500(self):
        jobs = [{'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 2}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 0, 7, 7, 0, 0, 7, 1, 0, 2, 6, 1, 4, 7, 7, 1, 6, 1, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3501(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 5, 1, 0, 0, 2, 5, 2, 5, 0, 2, 6, 1, 6, 6, 0, 3, 2, 3, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3502(self):
        jobs = [{'arrival': 5, 'burst': 5, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 2, 1, 2, 3, 0, 3, 7, 2, 5, 0, 0, 0, 1, 7, 5, 2, 7, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3503(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 9, 'priority': 0}, {'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 2, 4, 4, 4, 3, 7, 4, 1, 6, 5, 5, 1, 3, 2, 2, 2, 7, 6, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3504(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 1}, {'arrival': 8, 'burst': 2, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 1}, {'arrival': 5, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 0, 3, 3, 0, 5, 6, 2, 7, 3, 2, 7, 4, 6, 1, 1, 7, 1, 2, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3505(self):
        jobs = [{'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 1, 'burst': 10, 'priority': 2}, {'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 5, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 0, 0, 0, 2, 3, 3, 1, 4, 3, 3, 2, 1, 4, 2, 4, 3, 5, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3506(self):
        jobs = [{'arrival': 2, 'burst': 2, 'priority': 2}, {'arrival': 3, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 8, 'priority': 2}, {'arrival': 2, 'burst': 5, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 0, 2, 4, 4, 4, 2, 3, 1, 4, 4, 1, 6, 5, 5, 3, 6, 3, 6, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3507(self):
        jobs = [{'arrival': 2, 'burst': 3, 'priority': 3}, {'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 4, 0, 6, 7, 3, 3, 1, 4, 5, 4, 5, 1, 4, 7, 0, 3, 4, 1, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3508(self):
        jobs = [{'arrival': 6, 'burst': 11, 'priority': 2}, {'arrival': 9, 'burst': 11, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 2, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 3, 2, 7, 1, 0, 0, 3, 3, 6, 5, 4, 6, 4, 3, 7, 7, 7, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3509(self):
        jobs = [{'arrival': 3, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 9, 'priority': 0}, {'arrival': 9, 'burst': 3, 'priority': 4}, {'arrival': 6, 'burst': 7, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 6, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 7, 5, 0, 7, 6, 5, 3, 0, 1, 1, 5, 6, 4, 7, 0, 7, 0, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3510(self):
        jobs = [{'arrival': 7, 'burst': 5, 'priority': 4}, {'arrival': 3, 'burst': 1, 'priority': 2}, {'arrival': 8, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 8, 'priority': 1}, {'arrival': 4, 'burst': 10, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 3, 3, 0, 0, 6, 3, 7, 6, 2, 6, 5, 7, 0, 2, 0, 7, 3, 0, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3511(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 0, 7, 7, 5, 4, 7, 1, 6, 2, 2, 7, 6, 0, 5, 4, 5, 1, 4, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3512(self):
        jobs = [{'arrival': 8, 'burst': 10, 'priority': 0}, {'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 6, 'priority': 3}, {'arrival': 7, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 7, 5, 0, 6, 1, 4, 0, 3, 1, 6, 0, 2, 7, 0, 3, 4, 3, 2, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3513(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 2}, {'arrival': 3, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 6, 'priority': 4}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 6, 2, 0, 0, 7, 0, 3, 5, 4, 2, 0, 5, 3, 5, 4, 7, 1, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3514(self):
        jobs = [{'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 2, 1, 5, 5, 0, 5, 0, 0, 1, 6, 0, 5, 1, 7, 3, 1, 6, 6, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3515(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 9, 'priority': 2}, {'arrival': 9, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 8, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 4, 4, 4, 2, 0, 0, 1, 6, 4, 1, 2, 5, 6, 3, 2, 3, 1, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3516(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 3, 'priority': 3}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 1, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 1, 0, 6, 1, 0, 2, 3, 3, 0, 7, 5, 3, 3, 3, 1, 7, 7, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3517(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 7, 'priority': 2}, {'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 4}, {'arrival': 0, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 5, 3, 6, 4, 5, 2, 0, 3, 3, 0, 4, 5, 6, 7, 7, 1, 6, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3518(self):
        jobs = [{'arrival': 4, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 3, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 4, 4, 2, 6, 7, 3, 7, 7, 5, 6, 1, 6, 1, 6, 2, 0, 4, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3519(self):
        jobs = [{'arrival': 4, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 5, 'burst': 3, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 1, 'burst': 11, 'priority': 0}, {'arrival': 5, 'burst': 7, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 0, 5, 5, 3, 4, 1, 4, 5, 7, 2, 7, 2, 1, 6, 0, 3, 2, 1, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3520(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 3, 6, 1, 0, 0, 6, 3, 3, 0, 7, 4, 5, 1, 5, 3, 2, 4, 2]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3521(self):
        jobs = [{'arrival': 8, 'burst': 1, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 10, 'priority': 0}, {'arrival': 2, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 6, 0, 0, 4, 2, 7, 0, 7, 5, 4, 4, 1, 1, 3, 4, 7, 4, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3522(self):
        jobs = [{'arrival': 4, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 1, 'priority': 2}, {'arrival': 1, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 5, 4, 0, 6, 2, 5, 1, 7, 0, 6, 1, 7, 4, 7, 5, 2, 0, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3523(self):
        jobs = [{'arrival': 8, 'burst': 3, 'priority': 0}, {'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 2}, {'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 4, 6, 1, 3, 1, 6, 3, 6, 1, 1, 6, 0, 2, 5, 6, 1, 5, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3524(self):
        jobs = [{'arrival': 3, 'burst': 3, 'priority': 0}, {'arrival': 1, 'burst': 9, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 7, 'priority': 1}, {'arrival': 3, 'burst': 8, 'priority': 2}, {'arrival': 8, 'burst': 3, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 1, 2, 0, 4, 3, 0, 3, 0, 1, 7, 1, 6, 0, 0, 7, 6, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3525(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 3, 'burst': 10, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 4, 2, 5, 5, 6, 6, 6, 3, 2, 2, 4, 6, 7, 2, 4, 0, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3526(self):
        jobs = [{'arrival': 9, 'burst': 4, 'priority': 2}, {'arrival': 4, 'burst': 7, 'priority': 0}, {'arrival': 1, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 3, 1, 4, 1, 3, 3, 6, 3, 5, 6, 1, 6, 5, 2, 0, 6, 4, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3527(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 7, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 3, 3, 4, 1, 3, 1, 0, 3, 7, 5, 2, 3, 5, 3, 7, 2, 0, 6]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3528(self):
        jobs = [{'arrival': 3, 'burst': 5, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 3, 7, 2, 5, 7, 4, 0, 4, 1, 7, 2, 1, 2, 2, 7, 7, 1, 2, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3529(self):
        jobs = [{'arrival': 4, 'burst': 10, 'priority': 3}, {'arrival': 6, 'burst': 6, 'priority': 4}, {'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 2}, {'arrival': 8, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 7, 4, 0, 0, 0, 4, 4, 0, 1, 6, 1, 1, 4, 2, 4, 6, 0, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3530(self):
        jobs = [{'arrival': 6, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 9, 'burst': 5, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 2}, {'arrival': 6, 'burst': 3, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 2, 1, 1, 4, 5, 5, 6, 1, 4, 7, 5, 2, 2, 3, 0, 6, 1, 3, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3531(self):
        jobs = [{'arrival': 7, 'burst': 3, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 0, 7, 0, 0, 5, 4, 3, 3, 4, 7, 4, 5, 7, 7, 6, 0, 2, 1]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3532(self):
        jobs = [{'arrival': 5, 'burst': 10, 'priority': 0}, {'arrival': 2, 'burst': 7, 'priority': 4}, {'arrival': 5, 'burst': 7, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 3, 0, 1, 1, 0, 5, 7, 0, 0, 2, 5, 1, 1, 5, 5, 1, 2, 0, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3533(self):
        jobs = [{'arrival': 2, 'burst': 5, 'priority': 3}, {'arrival': 8, 'burst': 2, 'priority': 0}, {'arrival': 3, 'burst': 9, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 2, 6, 4, 5, 5, 6, 0, 3, 2, 0, 3, 5, 7, 4, 2, 5, 5, 4, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3534(self):
        jobs = [{'arrival': 7, 'burst': 7, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 3}, {'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 2}, {'arrival': 8, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 2, 6, 0, 4, 3, 6, 1, 3, 5, 4, 2, 7, 6, 1, 7, 7, 2, 3]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3535(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 2}, {'arrival': 0, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 2, 1, 7, 7, 0, 6, 4, 3, 1, 7, 0, 6, 5, 3, 6, 2, 5, 3, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3536(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 4}, {'arrival': 9, 'burst': 10, 'priority': 4}, {'arrival': 9, 'burst': 4, 'priority': 4}, {'arrival': 8, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 4, 7, 2, 7, 4, 2, 2, 6, 1, 3, 1, 0, 0, 3, 7, 7, 2, 7, 2]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3537(self):
        jobs = [{'arrival': 9, 'burst': 1, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 4}, {'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 4, 'burst': 8, 'priority': 2}, {'arrival': 3, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 0, 0, 5, 1, 7, 3, 4, 3, 5, 3, 4, 2, 7, 1, 1, 1, 1, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3538(self):
        jobs = [{'arrival': 1, 'burst': 3, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 4}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 6, 2, 5, 6, 6, 2, 4, 0, 3, 7, 7, 2, 0, 7, 3, 0, 7, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3539(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 1, 'priority': 0}, {'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 9, 'priority': 3}, {'arrival': 1, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 6, 4, 6, 6, 2, 5, 2, 5, 3, 7, 6, 7, 6, 7, 0, 3, 1, 1, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3540(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 1}, {'arrival': 9, 'burst': 9, 'priority': 1}, {'arrival': 9, 'burst': 2, 'priority': 3}, {'arrival': 0, 'burst': 1, 'priority': 3}, {'arrival': 6, 'burst': 4, 'priority': 1}, {'arrival': 9, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 5, 7, 2, 5, 3, 6, 5, 1, 0, 7, 4, 7, 6, 4, 2, 3, 7, 2, 1]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3541(self):
        jobs = [{'arrival': 3, 'burst': 3, 'priority': 3}, {'arrival': 1, 'burst': 1, 'priority': 4}, {'arrival': 3, 'burst': 3, 'priority': 1}, {'arrival': 4, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 8, 'priority': 1}, {'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 9, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 5, 7, 1, 5, 3, 0, 3, 5, 1, 2, 4, 7, 4, 4, 4, 1, 3, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3542(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 6, 'burst': 10, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 7, 5, 7, 1, 2, 7, 3, 1, 6, 6, 7, 4, 5, 3, 6, 3, 3, 5]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3543(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 5, 'burst': 6, 'priority': 4}, {'arrival': 3, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 3, 1, 0, 7, 1, 6, 2, 7, 3, 5, 2, 0, 2, 0, 2, 0, 5, 6, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3544(self):
        jobs = [{'arrival': 7, 'burst': 2, 'priority': 4}, {'arrival': 8, 'burst': 9, 'priority': 0}, {'arrival': 3, 'burst': 4, 'priority': 1}, {'arrival': 1, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 5, 'priority': 0}, {'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 4, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 0, 6, 1, 1, 5, 3, 3, 1, 5, 5, 4, 3, 7, 2, 5, 3, 0, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3545(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 2, 3, 7, 4, 4, 4, 2, 6, 0, 6, 5, 1, 2, 7, 7, 1, 5, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3546(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 3}, {'arrival': 6, 'burst': 1, 'priority': 2}, {'arrival': 2, 'burst': 4, 'priority': 1}, {'arrival': 3, 'burst': 6, 'priority': 2}, {'arrival': 5, 'burst': 11, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 6, 0, 5, 3, 2, 6, 4, 3, 5, 4, 5, 4, 2, 6, 7, 6, 1, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3547(self):
        jobs = [{'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 6, 'burst': 8, 'priority': 4}, {'arrival': 6, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 1, 5, 2, 7, 7, 7, 4, 3, 5, 6, 6, 1, 0, 6, 1, 4, 3, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3548(self):
        jobs = [{'arrival': 2, 'burst': 1, 'priority': 1}, {'arrival': 9, 'burst': 6, 'priority': 0}, {'arrival': 6, 'burst': 2, 'priority': 2}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 3, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 9, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 5, 7, 3, 0, 4, 4, 6, 3, 6, 7, 7, 4, 6, 2, 6, 2, 3, 1, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3549(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 0}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 4, 'burst': 3, 'priority': 2}, {'arrival': 8, 'burst': 11, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 5, 4, 6, 5, 4, 6, 6, 5, 2, 4, 0, 2, 4, 5, 3, 2, 0, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3550(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 0, 'burst': 7, 'priority': 3}, {'arrival': 8, 'burst': 11, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 4}, {'arrival': 8, 'burst': 3, 'priority': 1}, {'arrival': 7, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 5, 5, 3, 0, 0, 1, 0, 4, 0, 4, 3, 5, 4, 0, 2, 4, 7, 3]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3551(self):
        jobs = [{'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 1, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 5, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 0}, {'arrival': 0, 'burst': 3, 'priority': 2}, {'arrival': 6, 'burst': 1, 'priority': 0}, {'arrival': 7, 'burst': 4, 'priority': 1}, {'arrival': 2, 'burst': 8, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 5, 7, 2, 2, 5, 1, 3, 0, 4, 7, 2, 3, 7, 4, 5, 1, 1, 6, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3552(self):
        jobs = [{'arrival': 7, 'burst': 6, 'priority': 3}, {'arrival': 5, 'burst': 3, 'priority': 2}, {'arrival': 3, 'burst': 2, 'priority': 1}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 2, 'burst': 9, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 1}, {'arrival': 4, 'burst': 7, 'priority': 1}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 5, 5, 6, 6, 5, 6, 7, 5, 6, 3, 1, 3, 1, 5, 3, 4, 6, 5, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3553(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 5, 'burst': 4, 'priority': 4}, {'arrival': 5, 'burst': 1, 'priority': 3}, {'arrival': 5, 'burst': 7, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 2, 3, 4, 3, 2, 1, 0, 5, 1, 7, 4, 5, 2, 4, 2, 0, 7, 5]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3554(self):
        jobs = [{'arrival': 1, 'burst': 5, 'priority': 0}, {'arrival': 3, 'burst': 6, 'priority': 0}, {'arrival': 8, 'burst': 5, 'priority': 1}, {'arrival': 6, 'burst': 3, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 6, 6, 5, 2, 5, 0, 6, 2, 4, 0, 3, 0, 7, 3, 4, 5, 2, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3555(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 2}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 3, 'burst': 2, 'priority': 4}, {'arrival': 1, 'burst': 6, 'priority': 4}, {'arrival': 4, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 6, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 7, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 4, 6, 2, 3, 6, 1, 3, 5, 1, 4, 2, 3, 7, 6, 6, 2, 1, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3556(self):
        jobs = [{'arrival': 8, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 2, 'burst': 8, 'priority': 4}, {'arrival': 7, 'burst': 4, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 0, 0, 4, 3, 5, 0, 6, 4, 4, 1, 1, 6, 5, 2, 1, 5, 3, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3557(self):
        jobs = [{'arrival': 6, 'burst': 2, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 8, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 5, 5, 0, 4, 0, 2, 1, 3, 1, 5, 6, 6, 4, 6, 2, 5, 1, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3558(self):
        jobs = [{'arrival': 5, 'burst': 1, 'priority': 1}, {'arrival': 6, 'burst': 10, 'priority': 1}, {'arrival': 2, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 2, 2, 7, 3, 6, 1, 5, 5, 7, 2, 3, 5, 3, 5, 2, 5, 3, 6, 2]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3559(self):
        jobs = [{'arrival': 6, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 7, 'priority': 3}, {'arrival': 7, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 0, 2, 2, 6, 3, 2, 5, 3, 2, 0, 3, 2, 3, 6, 5, 4, 7, 0, 5]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3560(self):
        jobs = [{'arrival': 8, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 3}, {'arrival': 9, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 2, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 7, 4, 4, 7, 1, 0, 3, 3, 0, 0, 6, 7, 3, 0, 4, 3, 1, 7, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3561(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 3}, {'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 2, 'burst': 5, 'priority': 4}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 6, 2, 1, 0, 0, 7, 3, 0, 4, 7, 4, 2, 6, 3, 1, 0, 5, 4, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3562(self):
        jobs = [{'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 4, 'burst': 11, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 10, 'priority': 4}, {'arrival': 8, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 4, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 6, 6, 0, 3, 6, 4, 1, 5, 5, 1, 1, 4, 3, 2, 5, 6, 1, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3563(self):
        jobs = [{'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 8, 'burst': 10, 'priority': 3}, {'arrival': 8, 'burst': 7, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 0}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 0, 4, 6, 4, 2, 4, 1, 5, 0, 4, 0, 3, 0, 5, 5, 0, 2, 1]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3564(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 5, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 0}, {'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 0, 3, 2, 7, 7, 3, 7, 4, 5, 4, 5, 7, 1, 5, 6, 6, 4, 2]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3565(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 6, 'burst': 5, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 1}, {'arrival': 4, 'burst': 9, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 6, 7, 2, 2, 5, 6, 2, 5, 2, 3, 5, 5, 3, 5, 4, 6, 0, 7]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3566(self):
        jobs = [{'arrival': 0, 'burst': 4, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 4}, {'arrival': 1, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 7, 1, 6, 3, 0, 7, 1, 4, 7, 2, 1, 5, 5, 4, 5, 6, 5, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3567(self):
        jobs = [{'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 10, 'priority': 1}, {'arrival': 9, 'burst': 1, 'priority': 4}, {'arrival': 9, 'burst': 5, 'priority': 0}, {'arrival': 6, 'burst': 3, 'priority': 2}, {'arrival': 6, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 3, 6, 5, 0, 6, 6, 1, 5, 5, 5, 1, 6, 4, 0, 7, 4, 3, 2, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3568(self):
        jobs = [{'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 6, 'burst': 3, 'priority': 2}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 7, 3, 4, 0, 7, 3, 5, 4, 0, 7, 7, 1, 7, 5, 1, 7, 0, 7, 7]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3569(self):
        jobs = [{'arrival': 9, 'burst': 9, 'priority': 0}, {'arrival': 7, 'burst': 11, 'priority': 1}, {'arrival': 4, 'burst': 6, 'priority': 0}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 9, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 6, 2, 1, 6, 6, 1, 4, 3, 0, 6, 2, 6, 2, 6, 6, 3, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3570(self):
        jobs = [{'arrival': 5, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 7, 'priority': 2}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 6, 2, 7, 7, 1, 5, 5, 7, 4, 5, 6, 7, 4, 1, 0, 5, 6, 6, 4]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3571(self):
        jobs = [{'arrival': 3, 'burst': 9, 'priority': 4}, {'arrival': 7, 'burst': 3, 'priority': 2}, {'arrival': 4, 'burst': 3, 'priority': 1}, {'arrival': 0, 'burst': 2, 'priority': 3}, {'arrival': 6, 'burst': 7, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 2}, {'arrival': 4, 'burst': 6, 'priority': 0}, {'arrival': 4, 'burst': 9, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 4, 0, 3, 7, 4, 7, 4, 2, 5, 7, 3, 1, 4, 0, 2, 2, 6, 0, 4]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3572(self):
        jobs = [{'arrival': 7, 'burst': 1, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 3}, {'arrival': 2, 'burst': 6, 'priority': 1}, {'arrival': 7, 'burst': 11, 'priority': 2}, {'arrival': 1, 'burst': 10, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 0}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 6, 4, 1, 7, 7, 6, 7, 2, 1, 4, 3, 4, 5, 0, 2, 6, 1, 5, 4]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3573(self):
        jobs = [{'arrival': 8, 'burst': 2, 'priority': 0}, {'arrival': 5, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 4, 'priority': 3}, {'arrival': 7, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 3, 5, 2, 1, 0, 2, 7, 6, 0, 7, 7, 7, 1, 0, 3, 6, 0, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3574(self):
        jobs = [{'arrival': 6, 'burst': 5, 'priority': 1}, {'arrival': 1, 'burst': 6, 'priority': 1}, {'arrival': 2, 'burst': 3, 'priority': 0}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 6, 'burst': 4, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 1, 4, 5, 6, 1, 1, 7, 1, 6, 6, 6, 3, 6, 0, 2, 4, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3575(self):
        jobs = [{'arrival': 5, 'burst': 2, 'priority': 2}, {'arrival': 1, 'burst': 2, 'priority': 3}, {'arrival': 2, 'burst': 9, 'priority': 3}, {'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 6, 'burst': 5, 'priority': 4}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 3, 'burst': 6, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 2, 1, 3, 3, 7, 0, 6, 1, 1, 7, 6, 7, 2, 0, 1, 4, 0, 2, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3576(self):
        jobs = [{'arrival': 6, 'burst': 8, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 5, 4, 2, 4, 1, 3, 1, 2, 7, 1, 6, 1, 0, 0, 3, 7, 0, 6, 6]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3577(self):
        jobs = [{'arrival': 4, 'burst': 4, 'priority': 4}, {'arrival': 6, 'burst': 9, 'priority': 0}, {'arrival': 5, 'burst': 6, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 0, 5, 0, 2, 0, 4, 1, 4, 5, 5, 0, 4, 4, 1, 5, 7, 7, 7, 7]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3578(self):
        jobs = [{'arrival': 3, 'burst': 7, 'priority': 4}, {'arrival': 8, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 1, 6, 2, 6, 1, 2, 2, 1, 4, 6, 0, 4, 4, 2, 2, 1, 4, 7, 4]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3579(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 2}, {'arrival': 7, 'burst': 5, 'priority': 0}, {'arrival': 0, 'burst': 6, 'priority': 0}, {'arrival': 5, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 3}, {'arrival': 4, 'burst': 10, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 7, 0, 3, 2, 2, 2, 3, 3, 6, 2, 1, 7, 2, 3, 7, 4, 6, 2, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3580(self):
        jobs = [{'arrival': 3, 'burst': 6, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 8, 'priority': 1}, {'arrival': 1, 'burst': 4, 'priority': 0}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 4, 6, 6, 2, 2, 6, 1, 5, 2, 0, 3, 0, 1, 6, 0, 2, 5, 5]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3581(self):
        jobs = [{'arrival': 0, 'burst': 7, 'priority': 0}, {'arrival': 6, 'burst': 4, 'priority': 1}, {'arrival': 8, 'burst': 1, 'priority': 3}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [5, 1, 7, 0, 1, 2, 2, 1, 0, 6, 2, 0, 3, 7, 7, 5, 5, 1, 5, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3582(self):
        jobs = [{'arrival': 0, 'burst': 11, 'priority': 4}, {'arrival': 3, 'burst': 1, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 0}, {'arrival': 4, 'burst': 2, 'priority': 4}, {'arrival': 0, 'burst': 6, 'priority': 2}, {'arrival': 1, 'burst': 8, 'priority': 2}, {'arrival': 9, 'burst': 5, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 5, 7, 7, 3, 5, 5, 1, 7, 3, 6, 4, 6, 6, 7, 2, 7, 6, 1]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3583(self):
        jobs = [{'arrival': 9, 'burst': 5, 'priority': 4}, {'arrival': 0, 'burst': 7, 'priority': 1}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 1, 2, 1, 5, 1, 0, 1, 1, 7, 6, 6, 6, 6, 0, 4, 3, 5, 3, 0]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3584(self):
        jobs = [{'arrival': 7, 'burst': 4, 'priority': 0}, {'arrival': 8, 'burst': 8, 'priority': 2}, {'arrival': 4, 'burst': 4, 'priority': 1}, {'arrival': 0, 'burst': 3, 'priority': 0}, {'arrival': 4, 'burst': 8, 'priority': 3}, {'arrival': 4, 'burst': 1, 'priority': 3}, {'arrival': 0, 'burst': 3, 'priority': 1}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [0, 6, 1, 5, 1, 6, 4, 2, 5, 2, 2, 1, 5, 2, 4, 2, 2, 3, 5, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3585(self):
        jobs = [{'arrival': 7, 'burst': 11, 'priority': 0}, {'arrival': 2, 'burst': 6, 'priority': 1}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 0, 5, 2, 7, 2, 4, 7, 3, 3, 2, 0, 5, 2, 6, 3, 7, 2, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3586(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 1}, {'arrival': 8, 'burst': 7, 'priority': 4}, {'arrival': 4, 'burst': 9, 'priority': 3}, {'arrival': 5, 'burst': 2, 'priority': 1}, {'arrival': 5, 'burst': 2, 'priority': 3}, {'arrival': 3, 'burst': 11, 'priority': 2}, {'arrival': 3, 'burst': 7, 'priority': 2}, {'arrival': 2, 'burst': 1, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 1, 7, 4, 7, 0, 6, 1, 4, 3, 4, 6, 0, 0, 5, 7, 7, 2, 6, 7]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3587(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 2, 'priority': 2}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 4, 3, 1, 2, 2, 5, 5, 4, 6, 2, 4, 0, 1, 2, 3, 4, 2, 1, 2]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3588(self):
        jobs = [{'arrival': 9, 'burst': 11, 'priority': 1}, {'arrival': 2, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 5, 'priority': 1}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 3, 7, 7, 1, 3, 1, 7, 1, 1, 0, 5, 3, 7, 3, 6, 1, 1, 2, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3589(self):
        jobs = [{'arrival': 5, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 1}, {'arrival': 3, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 2, 'priority': 3}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 3, 4, 1, 3, 2, 0, 6, 5, 7, 2, 4, 5, 0, 5, 2, 5, 0, 4, 6]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3590(self):
        jobs = [{'arrival': 0, 'burst': 5, 'priority': 0}, {'arrival': 4, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 0, 4, 5, 7, 5, 2, 1, 2, 4, 4, 7, 1, 7, 1, 0, 6, 3, 0]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3591(self):
        jobs = [{'arrival': 4, 'burst': 11, 'priority': 0}, {'arrival': 4, 'burst': 11, 'priority': 3}, {'arrival': 8, 'burst': 10, 'priority': 1}, {'arrival': 3, 'burst': 7, 'priority': 3}, {'arrival': 0, 'burst': 4, 'priority': 3}, {'arrival': 4, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 0}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [3, 1, 5, 7, 4, 1, 5, 2, 7, 0, 6, 0, 7, 3, 7, 3, 4, 0, 3, 5]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3592(self):
        jobs = [{'arrival': 5, 'burst': 5, 'priority': 2}, {'arrival': 3, 'burst': 10, 'priority': 3}, {'arrival': 7, 'burst': 9, 'priority': 4}, {'arrival': 6, 'burst': 5, 'priority': 3}, {'arrival': 0, 'burst': 2, 'priority': 2}, {'arrival': 6, 'burst': 8, 'priority': 2}, {'arrival': 0, 'burst': 8, 'priority': 3}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 6, 2, 2, 1, 5, 1, 2, 2, 5, 0, 7, 2, 6, 1, 0, 0, 7, 6, 3]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3593(self):
        jobs = [{'arrival': 6, 'burst': 10, 'priority': 3}, {'arrival': 3, 'burst': 5, 'priority': 2}, {'arrival': 7, 'burst': 10, 'priority': 4}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [4, 4, 7, 3, 1, 1, 3, 1, 0, 7, 4, 7, 2, 7, 3, 2, 6, 1, 7, 6]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3594(self):
        jobs = [{'arrival': 2, 'burst': 4, 'priority': 0}, {'arrival': 0, 'burst': 6, 'priority': 1}, {'arrival': 0, 'burst': 1, 'priority': 4}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [6, 5, 3, 1, 0, 2, 0, 4, 4, 7, 0, 6, 3, 4, 1, 2, 7, 7, 0, 0]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3595(self):
        jobs = [{'arrival': 5, 'burst': 8, 'priority': 4}, {'arrival': 0, 'burst': 9, 'priority': 1}, {'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 7, 'burst': 11, 'priority': 3}]
        result = schedule(jobs, 'fcfs', 1)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 6, 1, 6, 4, 7, 6, 6, 0, 2, 6, 7, 3, 6, 0, 4, 2, 7, 2, 6]
        result = paging(refs, 1, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 1 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3596(self):
        jobs = [{'arrival': 9, 'burst': 7, 'priority': 3}, {'arrival': 3, 'burst': 4, 'priority': 1}, {'arrival': 2, 'burst': 7, 'priority': 0}, {'arrival': 7, 'burst': 1, 'priority': 4}, {'arrival': 5, 'burst': 5, 'priority': 2}]
        result = schedule(jobs, 'sjf', 2)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [1, 7, 5, 1, 0, 4, 6, 1, 2, 6, 6, 6, 7, 1, 6, 4, 3, 3, 4, 0]
        result = paging(refs, 2, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 2 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3597(self):
        jobs = [{'arrival': 0, 'burst': 1, 'priority': 0}, {'arrival': 1, 'burst': 4, 'priority': 4}, {'arrival': 4, 'burst': 2, 'priority': 1}, {'arrival': 3, 'burst': 2, 'priority': 4}]
        result = schedule(jobs, 'priority', 3)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 7, 1, 2, 2, 5, 5, 4, 5, 4, 0, 7, 3, 5, 6, 6, 7, 7, 2, 0]
        result = paging(refs, 3, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 3 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3598(self):
        jobs = [{'arrival': 8, 'burst': 6, 'priority': 1}, {'arrival': 6, 'burst': 4, 'priority': 2}, {'arrival': 0, 'burst': 10, 'priority': 2}, {'arrival': 7, 'burst': 9, 'priority': 3}, {'arrival': 9, 'burst': 3, 'priority': 3}]
        result = schedule(jobs, 'rr', 4)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [2, 2, 2, 2, 7, 7, 0, 7, 0, 7, 1, 0, 2, 0, 1, 3, 7, 3, 1, 3]
        result = paging(refs, 4, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 4 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])

    def test_scenario_3599(self):
        jobs = [{'arrival': 4, 'burst': 8, 'priority': 0}, {'arrival': 9, 'burst': 11, 'priority': 3}, {'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 8, 'burst': 11, 'priority': 3}, {'arrival': 6, 'burst': 9, 'priority': 2}, {'arrival': 2, 'burst': 2, 'priority': 1}, {'arrival': 0, 'burst': 8, 'priority': 4}, {'arrival': 1, 'burst': 8, 'priority': 0}]
        result = schedule(jobs, 'srtf', 5)
        self.assertEqual(sum(p["burst"] for p in jobs), sum(s["end"]-s["start"] for s in result["timeline"] if s["id"] != "Idle"))
        self.assertTrue(all(p["waiting"] >= 0 for p in result["processes"]))
        self.assertTrue(all(p["finish"] >= p["arrival"] + p["burst"] for p in result["processes"]))
        refs = [7, 0, 2, 0, 5, 0, 3, 7, 6, 0, 6, 1, 5, 7, 0, 1, 1, 4, 2, 7]
        result = paging(refs, 5, "lru")
        self.assertEqual(result["hits"] + result["faults"], len(refs))
        self.assertTrue(all(len(s["frames"]) <= 5 for s in result["steps"]))
        self.assertLessEqual(paging(refs, 3, "optimal")["faults"], paging(refs, 3, "fifo")["faults"])
