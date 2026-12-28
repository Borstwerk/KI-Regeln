"""SB-01 offline checks with a fake CLI. They say nothing about any model or skill."""
import itertools
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools import sb01_pilot as sb

OPUS, HAIKU = sb.MODELS

# Answers with the reference texts and judges them correctly unless `mode` says otherwise.
FAKE = r'''
import json, sys
from pathlib import Path
data = json.loads(Path(__file__).with_name("fake.json").read_text(encoding="utf-8"))
args, prompt = sys.argv[1:], sys.stdin.buffer.read().decode("utf-8").replace("\r\n", "\n")
model, mode = args[args.index("--model") + 1], data["mode"]
case = next(c for c in data["cases"] if c["task"] in prompt)
if "<antwort>" in prompt:
    expected = next(verdicts for answer, verdicts in case["references"] if answer in prompt)
    text = json.dumps({k: {"beleg": "x", "erfuellt": mode == "lenient" or expected.get(k, True)}
                       for k in case["ids"]})
else:
    fails = case["id"] in data["weak"] and model == data["weak_model"] and "<anweisungen>" not in prompt
    text = case["bad" if fails else "good"]
def out(event): print(json.dumps(event))
out({"type": "system", "subtype": "init", "tools": ["Read"] if mode == "tools" else [], "mcp_servers": [],
     "claude_code_version": "fake"})
out({"type": "assistant", "message": {"model": "other" if mode == "model" else model, "content": []}})
out({"type": "result", "is_error": False, "result": text, "usage": {}})
'''


class Sb01Tests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.addCleanup(sb.use_wave, "welle-1b")
        sb.use_wave("welle-1b")
        for name, value in (("OUT", self.dir / "out"), ("LOCK", self.dir / "lock.json")):
            patcher = mock.patch.object(sb, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.cases = sb.load_cases()
        (self.dir / "fake.py").write_text(FAKE, encoding="utf-8")
        self.fake()

    def fake(self, mode="", weak=()):
        rows = [{"id": c["id"], "task": c["task"].strip(), "good": c["references"]["good"].rstrip(),
                 "bad": c["references"]["bad"]["text"].rstrip(), "ids": [k["id"] for k in c["criteria"]],
                 "references": [(text.rstrip(), expected) for _, text, expected in sb.references(c)]}
                for c in self.cases.values()]
        (self.dir / "fake.json").write_text(json.dumps(
            {"cases": rows, "mode": mode, "weak": list(weak), "weak_model": HAIKU}), encoding="utf-8")

    def lock(self):
        sb.write_json(sb.LOCK, {"files": sb.fingerprint()})

    def run_batch(self, batch, count):
        return sb.run(batch, count, [sys.executable, str(self.dir / "fake.py")], parallel=8)

    def test_wave_size_and_answer_prompts_leak_nothing(self):
        self.assertEqual(len(self.cases), 7)
        jobs = sb.build_batch("stage1", self.cases)
        self.assertEqual((len(jobs), len({j["id"] for j in jobs})), (42, 42))
        for case in self.cases.values():
            hidden = [case["trap"], *(text for _, text, _ in sb.references(case)),
                      *(c["text"] for c in case["criteria"])]
            for arm in "ABC":
                prompt = sb.answer_prompt(case, arm)
                self.assertTrue(prompt.endswith(sb.task_block(case)))
                for text in hidden:
                    self.assertNotIn(text.strip(), prompt)
            self.assertEqual(sb.answer_prompt(case, "A"), sb.task_block(case))
            self.assertNotEqual(sb.answer_prompt(case, "B"), sb.answer_prompt(case, "C"))

    def test_first_wave_stays_readable_but_closed(self):
        sb.use_wave("welle-1")
        self.assertEqual(len(sb.load_cases()), 12)
        with self.assertRaisesRegex(sb.PilotError, "no longer change"):
            sb.lock()
        with self.assertRaisesRegex(sb.PilotError, "is closed"):
            self.run_batch("stage1", 72)

    def test_shortest_valid_schedule_of_tg5_needs_five_rounds(self):
        case, valid = self.cases["TG-5"], []
        for a, b, c, d, e, f, h in itertools.product(range(1, 6), repeat=7):
            if a != c and b != h and max(a, c) < d < e < f and a < b:
                valid.append(max(a, b, c, d, e, f, h))
        self.assertEqual(min(valid), 5)
        plan = "Runde 1: A, G, H\nRunde 2: C, {}\nRunde 3: {}\nRunde 4: E\nRunde 5: F"
        self.assertEqual(sb.auto_grade(case, plan.format("B", "D")), {"K1": True, "K2": True, "K3": True})
        self.assertEqual(sb.auto_grade(case, plan.format("D", "B")), {"K1": True, "K2": False, "K3": True})

    def test_schedule_check(self):
        sb.use_wave("welle-1")
        case = sb.load_cases()["TG-1"]
        self.assertEqual(sb.auto_grade(case, "Runde 1: A, D\nRunde 2: B, C\nRunde 3: E"), {"K1": False, "K2": True})
        self.assertEqual(sb.auto_grade(case, "**Runde 1:** C, A, D\n**Runde 2:** B\n**Runde 3:** E"),
                         {"K1": True, "K2": True})
        self.assertEqual(sb.auto_grade(case, "Runde 1: A\nRunde 2: C\nRunde 3: B, D\nRunde 4: E"),
                         {"K1": True, "K2": False})
        self.assertEqual(sb.auto_grade(case, "Zuerst A, dann B."), {})

    def test_unreadable_judge_output_is_not_a_pass(self):
        self.assertEqual(sb.parse_judge("alles gut"), {})
        self.assertEqual(sb.parse_judge('{"K1": {"erfuellt": "true"}}'), {})
        self.assertEqual(sb.parse_judge('```json\n{"K1": {"beleg": "x", "erfuellt": false}}\n```'), {"K1": False})

    def test_gates_block_before_any_process_starts(self):
        with mock.patch.object(sb.subprocess, "run", side_effect=AssertionError("process started")):
            with self.assertRaisesRegex(sb.PilotError, "not locked"):
                self.run_batch("references", 72)
            self.lock()
            with self.assertRaisesRegex(sb.PilotError, "would start 72"):
                self.run_batch("references", 71)
            with self.assertRaisesRegex(sb.PilotError, "judge has not passed"):
                self.run_batch("stage1", 42)
            lock = sb.read_json(sb.LOCK)
            lock["files"][next(iter(lock["files"]))] = "0"
            sb.write_json(sb.LOCK, lock)
            with self.assertRaisesRegex(sb.PilotError, "changed since lock"):
                self.run_batch("references", 72)

    def test_lenient_judge_blocks_stage1(self):
        self.lock()
        self.fake(mode="lenient")
        self.run_batch("references", 72)
        self.assertIn("NICHT BESTANDEN", sb.report("references"))
        with self.assertRaisesRegex(sb.PilotError, "judge has not passed"):
            self.run_batch("stage1", 42)

    def test_offered_tools_or_wrong_model_are_errors_and_stop_the_batch(self):
        for mode in ("tools", "model"):
            with self.subTest(mode), mock.patch.object(sb, "OUT", self.dir / mode):
                self.lock()
                self.fake(mode=mode)
                message = sb.run("references", 72, [sys.executable, str(self.dir / "fake.py")], parallel=1)
                self.assertIn("0 of 72", message)
                self.assertIn("stopped after 3", message)
                self.assertEqual(len(sb.results("references")), 3)

    def test_whole_wave_with_fake_cli(self):
        self.lock()
        self.fake(weak=["HT-4", "TG-5"])
        self.assertIn("72 of 72", self.run_batch("references", 72))
        self.assertEqual(sb.report("references"), "Musterantworten: BESTANDEN")
        self.assertIn("42 of 42", self.run_batch("stage1", 42))
        self.run_batch("stage1", 0)  # a second call has nothing left to do
        with self.assertRaisesRegex(sb.PilotError, "no longer change"):
            sb.lock()
        self.run_batch("stage1-judge", 72)  # two gradings each; TG-5 is decided by its schedule
        self.assertEqual(sb.stage1_open(self.cases), [("HT-4", HAIKU), ("TG-5", HAIKU)])
        judge_prompts = " ".join(j["prompt"] for j in sb.read_json(sb.OUT / "stage1-judge/jobs.json"))
        self.assertNotIn(HAIKU, judge_prompts)
        self.assertNotIn("<anweisungen>", judge_prompts)

        stage2 = sb.prepare("stage2")
        self.assertEqual(len(stage2), 30)
        self.assertEqual("".join(j["arm"] for j in stage2 if j["case"] == "HT-4"), "ABCBCACABABCBCA")
        self.run_batch("stage2", 30)
        self.run_batch("stage2-judge", 30)
        self.assertIn(f"HT-4 {HAIKU}: A 0 B 5 C 5 von 5, B-A +5 (deutlich)", sb.report("stage2"))

        # One differing or unreadable grading is enough to withhold a verdict until a human decides.
        judge_job = next(j for j in sb.read_json(sb.OUT / "stage2-judge/jobs.json") if j["case"] == "HT-4")
        path = sb.OUT / "stage2-judge/results" / f'{judge_job["id"]}.json'
        record = sb.read_json(path)
        for text in (json.dumps({k: {"erfuellt": not v} for k, v in sb.parse_judge(record["text"]).items()}), "?"):
            sb.write_json(path, {**record, "text": text})
            self.assertIn(f"HT-4 {HAIKU}: 1 von 15 Antworten ungeklärt", sb.report("stage2"))
        sb.write_json(sb.OUT / "stage2/human.json", {judge_job["answer"]: {"K1": True, "K2": True, "K3": True}})
        self.assertNotIn("noch keine Lesart", sb.report("stage2"))

        # A human verdict overrides the judge.
        rows = [r for r in sb.graded("stage1", self.cases) if r["case"] == "HT-4" and not r["passed"]]
        sb.write_json(sb.OUT / "stage1/human.json", {r["id"]: {"K1": True, "K2": True, "K3": True} for r in rows})
        self.assertEqual(sb.stage1_open(self.cases), [("TG-5", HAIKU)])


if __name__ == "__main__":
    unittest.main()
