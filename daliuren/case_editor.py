"""Local-only research case editor. Source observations are entered by the reader."""
import tkinter as tk
from tkinter import ttk, filedialog
from pathlib import Path
from .case_file import draft_case_text, dumps_case, loads_case, load_case, save_case
from .case_fixtures import frozen_cases
from .case_replay import replay_case
from .desktop_model import case_report_text


class CaseEditor:
    def __init__(self, app, inputs=None):
        self.app = app
        self.window = tk.Toplevel(app.root)
        self.window.title("自建课例 · 本地研究文件")
        self.window.geometry("850x650")
        self.window.transient(app.root)
        panel = ttk.Frame(self.window, padding=10)
        panel.pack(fill="both", expand=True)
        ttk.Label(panel, wraplength=800, text=(
            "录入真实来源、页码和原图字段；程序不会从计算结果填入原始观察。"
            "observations 中每项含 path、expected、source；例如 /lessons/1/heaven，"
            "/transmissions/2/general，/palaces/戌/xun_dun。未知未记录字段请省略，"
            "明确空值才用 null。original_header 有值时须保留对应 is_header=true 的复算输入。"
            "新文件仅保存在本地，不会上传。")).pack(fill="x")
        bar = ttk.Frame(panel)
        bar.pack(fill="x", pady=4)
        ttk.Button(bar, text="打开本地课例", command=self.open_file).pack(side="left")
        ttk.Button(bar, text="保存为新文件", command=self.save_file).pack(side="left")
        ttk.Button(bar, text="校验并复算", command=lambda: app.guarded(self.replay)).pack(side="left")
        ttk.Button(bar, text="导出复算报告", command=self.export_report).pack(side="left")
        self.example = ttk.Combobox(panel, state="readonly", values=tuple(c.case_id for c in frozen_cases()))
        self.example.pack(fill="x", pady=3)
        ttk.Button(panel, text="载入选定冻结课例作为样例（替换编辑区）",
                   command=lambda: app.guarded(self.load_example)).pack(anchor="w")
        frame = ttk.Frame(panel)
        frame.pack(fill="both", expand=True)
        self.text = tk.Text(frame, wrap="none", undo=True)
        v = ttk.Scrollbar(frame, command=self.text.yview)
        h = ttk.Scrollbar(frame, orient="horizontal", command=self.text.xview)
        self.text.configure(yscrollcommand=v.set, xscrollcommand=h.set)
        v.pack(side="right", fill="y")
        h.pack(side="bottom", fill="x")
        self.text.pack(fill="both", expand=True)
        self.options = ttk.Combobox(panel, state="readonly")
        self.options.pack(fill="x", pady=3)
        ttk.Button(panel, text="打开指定复算输入（不裁定史实）",
                   command=lambda: app.guarded(self.open_replay)).pack(anchor="w")
        self.info = tk.StringVar()
        ttk.Label(panel, textvariable=self.info, wraplength=800).pack(fill="x")
        self.report = None
        self.replayed_text = None
        self.set_text(draft_case_text(inputs))

    def get_text(self):
        return self.text.get("1.0", "end-1c")

    def set_text(self, text):
        self.text.delete("1.0", "end")
        self.text.insert("1.0", text)
        self.report = None
        self.replayed_text = None
        self.options.configure(values=())
        self.options.set("")
        self.info.set("请填写实际来源及观察字段，再校验复算。")

    def load_example(self):
        case = next((c for c in frozen_cases() if c.case_id == self.example.get()), None)
        if case is None:
            raise ValueError("请选择一个冻结课例")
        self.set_text(dumps_case(case))

    def open_file(self):
        path = filedialog.askopenfilename(parent=self.window, filetypes=[("研究课例 JSON","*.json")])
        if path:
            self.app.guarded(lambda: self.set_text(dumps_case(load_case(path))))

    def save_file(self):
        def action():
            case = loads_case(self.get_text())
            path = filedialog.asksaveasfilename(parent=self.window, defaultextension=".json",
                                               filetypes=[("研究课例 JSON","*.json")])
            if path:
                save_case(path, case)
                self.info.set("已保存为新文件；来源陈述本身仍需独立核验。")
        self.app.guarded(action)

    def replay(self):
        text = self.get_text()
        self.report = None
        self.replayed_text = None
        self.options.configure(values=())
        self.options.set("")
        report = replay_case(loads_case(text))
        self.report = report
        self.replayed_text = text
        self.options.configure(values=tuple(key for key, _ in report.charts))
        self.app.set_details(case_report_text(report))
        self.info.set("复算完成；原记字段与计算结果分别保留，未自动裁定候选。")
        return report

    def current_report(self):
        if self.report is None or self.replayed_text != self.get_text():
            raise ValueError("请先对当前编辑内容重新复算")
        return self.report

    def open_replay(self):
        report = self.current_report()
        if not self.options.get():
            raise ValueError("请明确选择复算输入")
        self.app.open_record(dict(report.charts)[self.options.get()])
        self.app.status.set("研究课例复算输入，仅供查看，不代表史实裁定。")
        self.window.destroy()

    def export_report(self):
        def action():
            report = self.current_report()
            path = filedialog.asksaveasfilename(parent=self.window, defaultextension=".txt",
                                               filetypes=[("复算报告","*.txt")])
            if path:
                with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
                    stream.write(case_report_text(report) + "\n")
        self.app.guarded(action)
