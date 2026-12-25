"""Hardware-free checks of the recovered implementation; never accesses SPI."""
import contextlib
import io
from pathlib import Path
import runpy
import sys
import types
import unittest
from unittest.mock import patch

TIMER = Path(__file__).resolve().parents[1] / "timer.py"

def simulate(events, end_at):
    clock = 0.0
    writes = []
    def sleep(seconds):
        nonlocal clock
        clock += seconds
        if clock > end_at:
            raise KeyboardInterrupt
    class Board:
        def read(self):
            return next((mask for start, stop, mask in events
                         if start <= clock < stop), 0)
        def write(self, value):
            writes.append((clock, value))
    fake_time = types.SimpleNamespace(monotonic=lambda: clock, sleep=sleep)
    fake_io = types.SimpleNamespace(PiFace=Board)
    output = io.StringIO()
    exit_code = None
    with patch.dict(sys.modules, {"time": fake_time, "pifaceio": fake_io}), \
         patch.object(sys, "argv", [str(TIMER), "--test"]), \
         contextlib.redirect_stdout(output):
        try:
            runpy.run_path(str(TIMER), run_name="__main__")
        except SystemExit as exc:
            exit_code = exc.code
    return writes, output.getvalue(), exit_code

class TimerTests(unittest.TestCase):
    def test_presets_and_completion(self):
        for mask, minutes in [(8, 5), (4, 10), (2, 15), (1, 30)]:
            with self.subTest(minutes=minutes):
                writes, output, code = simulate([(3, 3.3, mask)], minutes + 7)
                self.assertIn(f"Started: {minutes}", output)
                self.assertIn("TIME UP!", output)
                self.assertEqual(writes[-1][1], 0)
                self.assertTrue(all(not val & 3 for _, val in writes))
                self.assertIsNone(code)

    def test_startup_sweep(self):
        writes, _, _ = simulate([], 3)
        self.assertEqual([v for _, v in writes[:9]],
                         [0,4,8,16,32,64,128,252,0])

    def test_cancel(self):
        writes, output, _ = simulate([(3,3.3,8),(4,5.5,8)], 10)
        self.assertIn("Cancelled", output)
        self.assertNotIn("TIME UP!", output)
        self.assertEqual(writes[-1][1], 0)

    def test_shutdown_combo(self):
        writes, output, code = simulate([(3, 12, 3)], 15)
        self.assertEqual(code, 42)
        self.assertIn("Safe shutdown requested", output)
        self.assertNotIn("Started:", output)
        self.assertEqual([v for _, v in writes[-5:]], [252,120,48,0,0])

    def test_short_combo_does_not_start_or_shutdown(self):
        writes, output, code = simulate([(3,4,3)], 10)
        self.assertIsNone(code)
        self.assertNotIn("Started:", output)
        self.assertNotIn("Safe shutdown requested", output)

if __name__ == "__main__":
    unittest.main()
