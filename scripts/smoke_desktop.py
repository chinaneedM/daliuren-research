"""Real Tk window smoke test; optional screenshot under a real/Xvfb display."""
import argparse
import subprocess
import tempfile
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from daliuren.desktop import Desktop
from daliuren.desktop_model import manual_record, civil_record
from daliuren.chart_file import save_chart, load_chart


def assert_palaces_fit(app):
    buttons = [w for w in app.board.winfo_children() if isinstance(w, ttk.Button)]
    assert len(buttons) == 12
    for w in buttons:
        assert w.winfo_ismapped()
        assert w.winfo_reqwidth() <= w.winfo_width(), (w.cget("text"), w.winfo_reqwidth(), w.winfo_width())
        assert w.winfo_reqheight() <= w.winfo_height(), (w.cget("text"), w.winfo_reqheight(), w.winfo_height())


def run(screenshot=None):
    root = tk.Tk()
    try:
        app = Desktop(root)
        root.update()
        for var, value in zip(app.m, ("丁","亥","戌","巳","","","")):
            var.set(value)
        # No dialogs in the smoke path: call the same adapter and install.
        record = manual_record(*(x.get() for x in app.m))
        app.install(record)
        root.update_idletasks()
        root.update()
        assert root.winfo_ismapped()
        assert app.board.winfo_width() == app.board.winfo_height() > 200
        buttons = [w for w in app.board.winfo_children() if isinstance(w, ttk.Button)]
        assert_palaces_fit(app)
        assert len(app.roles.winfo_children()) == 30
        buttons[0].invoke()
        assert "宫位" in app.details.get("1.0","end")
        app.return_summary()
        assert "四课" in app.details.get("1.0","end")
        root.geometry("1000x740")
        root.update()
        assert app.board.winfo_width() == app.board.winfo_height() > 200
        assert_palaces_fit(app)
        from daliuren.solar_months import SolarTermTable
        from daliuren.solar_table_file import save_table, load_table
        from daliuren.desktop_model import compare_text, frozen_case_report, case_report_text
        original = app.active_table
        custom = SolarTermTable("SMOKE_TEST_ONLY", original.time_tolerance, original.terms)
        with tempfile.TemporaryDirectory() as tmp:
            table_path = Path(tmp) / "节气表.json"
            save_table(table_path, custom)
            app.set_table(load_table(table_path))
        batch = civil_record("2026-03-20 22:46","Asia/Shanghai","MIDNIGHT","TERM_INSTANT_CANDIDATE",
                             table=app.active_table)
        app.install(batch)
        root.update()
        assert app.scenario.current() == -1 and not app.board.winfo_children()
        app.scenario.current(1)
        app.render()
        root.update()
        assert app.record is batch and batch.selected is None
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "课盘.json"
            save_chart(p, batch)
            app.open_record(load_chart(p))
            root.update()
            assert app.scenario.current() == -1
            assert app.c[1].get() == "Asia/Shanghai"
            assert app.c[3].get() == "TERM_INSTANT_CANDIDATE"
            assert app.active_table == custom
            assert "差异：0 项" in compare_text(app.record, batch)
        app.set_details(case_report_text(frozen_case_report("JINZHEN-C1-XINSI")))
        assert "diagram_offset" in app.details.get("1.0","end")
        app.reset_table()
        assert app.active_table == original
        from daliuren.case_file import dumps_case, load_case, save_case
        from daliuren.case_fixtures import frozen_cases
        from daliuren.case_editor import CaseEditor
        case = frozen_cases()[2]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "研究课例.json"
            save_case(path, case)
            assert load_case(path) == case
        editor = CaseEditor(app)
        root.update()
        editor.set_text(dumps_case(case))
        report = editor.replay()
        assert len(report.charts) == 2 and editor.options.get() == ""
        editor.text.insert("end", " ")
        try:
            editor.current_report()
        except ValueError:
            pass
        else:
            raise AssertionError("Changed case must be replayed again")
        editor.replay()
        editor.options.current(1)
        editor.open_replay()
        root.update()
        assert app.record.inputs == case.replays[1].inputs
        assert app.record.inputs != case.original_header
        app.open_record(manual_record("丁","亥","戌","巳", current_year="丙午",
                                      birth_year="甲子", elapsed_years="42"))
        root.geometry("1120x800+20+20")
        root.update()
        assert app.advanced["elapsed_years"].get() == "42"
        assert app.advanced["birth_year"].get() == "甲子"
        assert app.scenario.current() == 0
        assert_palaces_fit(app)
        if screenshot:
            subprocess.run(["scrot", "--overwrite", screenshot], check=True)
            assert Path(screenshot).stat().st_size > 0
        from daliuren.atomic_file import write_new_text
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "报告.txt"
            write_new_text(target, "复算")
            try:
                write_new_text(target, "overwrite")
            except FileExistsError:
                pass
            else:
                raise AssertionError("Existing file overwritten")
            assert target.read_text(encoding="utf-8") == "复算"
            assert not list(target.parent.glob(".dlr-pending-*"))
        print("DLR_TK_SMOKE_OK")
    finally:
        root.destroy()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--screenshot")
    run(parser.parse_args().screenshot)
