import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from unittest.mock import patch
from daliuren.atomic_file import write_new_text
from daliuren.chart_file import save_chart, load_chart, ChartFileError
from daliuren.case_file import save_case, load_case
from daliuren.solar_table_file import save_table, load_table
from daliuren.desktop_model import manual_record
from daliuren.case_fixtures import frozen_cases
from daliuren.solar_months import bundled_solar_terms


class AtomicFileTests(unittest.TestCase):
    def test_four_file_types_roundtrip_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            values = (
                ("课盘.json", manual_record("丁","亥","戌","巳"), save_chart, load_chart),
                ("课例.json", frozen_cases()[0], save_case, load_case),
                ("历表.json", bundled_solar_terms(), save_table, load_table),
                ("报告.txt", "四课\n三传\n", write_new_text, lambda p:p.read_text(encoding="utf-8")),
            )
            for name, value, save, load in values:
                path = root / name
                save(path, value)
                before = path.read_bytes()
                self.assertEqual(load(path), value)
                with self.assertRaises(FileExistsError):
                    save(path, value)
                self.assertEqual(path.read_bytes(), before)
            self.assertFalse(list(root.glob(".dlr-pending-*")))

    def test_failed_sync_or_publication_leaves_no_partial_target(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "new.json"
            for operation in ("os.fsync", "_publish"):
                with patch("daliuren.atomic_file." + operation, side_effect=OSError("injected")):
                    with self.assertRaises(OSError):
                        write_new_text(path, "complete")
                self.assertFalse(path.exists())
                self.assertFalse(list(path.parent.glob(".dlr-pending-*")))

    def test_destination_created_during_publish_never_overwritten(self):
        from daliuren.atomic_file import _publish
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "new.json"
            def rival(temp, target):
                target.write_text("rival", encoding="utf-8")
                _publish(temp, target)
            with patch("daliuren.atomic_file._publish", side_effect=rival):
                with self.assertRaises(FileExistsError):
                    write_new_text(path, "mine")
            self.assertEqual(path.read_text(encoding="utf-8"), "rival")
            self.assertFalse(list(path.parent.glob(".dlr-pending-*")))

    def test_concurrent_writers_exactly_one_complete_winner(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "race.txt"
            gate = Barrier(8)
            def attempt(i):
                value = str(i) + "课" * 10000
                gate.wait(timeout=20)
                try:
                    write_new_text(path, value)
                    return value
                except FileExistsError:
                    return None
            with ThreadPoolExecutor(max_workers=8) as pool:
                results = list(pool.map(attempt, range(8)))
            winners = [r for r in results if r is not None]
            self.assertEqual(len(winners), 1)
            self.assertEqual(path.read_text(encoding="utf-8"), winners[0])
            self.assertFalse(list(path.parent.glob(".dlr-pending-*")))

    def test_process_death_before_publish_leaves_only_pending_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "crash.txt"
            code = ("import os,sys; import daliuren.atomic_file as a; "
                    "a._publish=lambda *args:os._exit(73); "
                    "a.write_new_text(sys.argv[1], 'complete')")
            result = subprocess.run([sys.executable, "-c", code, str(path)],
                                    check=False, timeout=30)
            self.assertEqual(result.returncode, 73)
            self.assertFalse(path.exists())
            pending = list(path.parent.glob(".dlr-pending-*"))
            self.assertEqual(len(pending), 1)
            self.assertEqual(pending[0].read_text(encoding="utf-8"), "complete")
            write_new_text(path, "retry")
            self.assertEqual(path.read_text(encoding="utf-8"), "retry")
            self.assertTrue(pending[0].exists())  # another invocation's data is retained

    def test_postpublish_sync_error_retains_complete_target(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "complete.txt"
            with patch("daliuren.atomic_file._sync_parent", side_effect=OSError("injected")):
                with self.assertRaisesRegex(OSError, "Complete target published"):
                    write_new_text(path, "complete")
            self.assertEqual(path.read_text(encoding="utf-8"), "complete")

    def test_corrupted_chart_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "corrupt.json"
            save_chart(path, manual_record("丁","亥","戌","巳"))
            raw = path.read_bytes()
            path.write_bytes(raw[:len(raw)//2])
            with self.assertRaises(ChartFileError):
                load_chart(path)
