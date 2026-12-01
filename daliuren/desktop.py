"""Offline Tk desktop prototype. Run: python -m daliuren.desktop."""
import json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from dataclasses import asdict
from .foundation import BRANCHES
from .transmissions import STEMS
from .chart_time import DayBoundary
from .solar_months import MonthGeneralBoundary
from .chart_file import save_chart, load_chart, dumps_chart
from .desktop_model import manual_record, civil_record, scenario_views, palace_text


class Desktop:
    def __init__(self, root):
        self.root = root
        self.record = None
        self.views = ()
        root.title("大六壬 · 确定性排盘 R1")
        root.geometry("1120x800")
        root.minsize(850, 650)
        bar = ttk.Frame(root, padding=8)
        bar.pack(fill="x")
        ttk.Button(bar, text="打开课盘 JSON", command=self.open_file).pack(side="left")
        ttk.Button(bar, text="保存新课盘 JSON", command=self.save_file).pack(side="left", padx=5)
        ttk.Button(bar, text="完整研究字段", command=self.show_all).pack(side="left")
        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="x", padx=8)
        manual = ttk.Frame(self.tabs, padding=8)
        civil = ttk.Frame(self.tabs, padding=8)
        self.tabs.add(manual, text="已知干支 · 手动起课")
        self.tabs.add(civil, text="民用时间 · 正时 / 活时")
        self.m = self.fields(manual, [
            ("日干", STEMS, ""), ("日支", BRANCHES, ""),
            ("月将", BRANCHES, ""), ("占时", BRANCHES, ""),
            ("月建（可空）", ("", *BRANCHES), ""),
            ("太岁支（可空）", ("", *BRANCHES), ""),
            ("本命支（可空）", ("", *BRANCHES), "")])
        ttk.Button(manual, text="手动起课", command=self.run_manual).grid(row=3, column=6, sticky="e")
        self.c = self.fields(civil, [
            ("本地日期时间 YYYY-MM-DD HH:MM", None, ""),
            ("IANA 时区，如 Asia/Shanghai", None, ""),
            ("换日规则（必选）", tuple(x.value for x in DayBoundary), ""),
            ("换将规则（必选）", tuple(x.value for x in MonthGeneralBoundary), ""),
            ("活时：支或数字（空为正时）", None, ""),
            ("重叠时刻 fold（可空）", ("","0","1"), ""),
            ("太岁支（可空）", ("", *BRANCHES), ""),
            ("本命支（可空）", ("", *BRANCHES), "")])
        ttk.Button(civil, text="时间起课", command=self.run_civil).grid(row=4, column=7, sticky="e")
        self.status = tk.StringVar(value="请选择起课入口；空白可选字段保留未知。")
        ttk.Label(root, textvariable=self.status, wraplength=1000).pack(fill="x", padx=10, pady=4)
        self.scenario = ttk.Combobox(root, state="readonly")
        self.scenario.pack(fill="x", padx=10)
        self.scenario.bind("<<ComboboxSelected>>", self.render)
        body = ttk.Panedwindow(root, orient="horizontal")
        body.pack(expand=True, fill="both", padx=8, pady=8)
        self.board = ttk.Frame(body, padding=4)
        right = ttk.Frame(body, padding=4)
        body.add(self.board, weight=3)
        body.add(right, weight=2)
        self.details = tk.Text(right, wrap="word", width=42, state="disabled")
        scroll = ttk.Scrollbar(right, command=self.details.yview)
        self.details.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.details.pack(expand=True, fill="both")

    @staticmethod
    def fields(parent, specs):
        variables = []
        for i, (label, choices, default) in enumerate(specs):
            row, col = divmod(i, 4)
            var = tk.StringVar(value=default)
            ttk.Label(parent, text=label).grid(row=row*2, column=col*2, columnspan=2, sticky="w")
            widget = (ttk.Entry(parent, textvariable=var, width=25) if choices is None else
                      ttk.Combobox(parent, textvariable=var, values=choices, state="readonly", width=23))
            widget.grid(row=row*2+1, column=col*2, columnspan=2, sticky="ew", padx=(0,5), pady=(0,5))
            variables.append(var)
            parent.columnconfigure(col*2, weight=1)
        return variables

    def guarded(self, action):
        try:
            action()
        except Exception as exc:
            messagebox.showerror("操作未完成", str(exc), parent=self.root)

    def run_manual(self):
        self.guarded(lambda: self.install(manual_record(*(x.get() for x in self.m))))

    def run_civil(self):
        self.guarded(lambda: self.install(civil_record(*(x.get() for x in self.c))))

    def install(self, record):
        views = scenario_views(record)
        self.record, self.views = record, views
        keys = tuple(key for key, _ in views)
        self.scenario.configure(values=keys)
        if len(keys) == 1:
            self.scenario.current(0)
        else:
            self.scenario.set("")
        self.status.set("唯一输入场景" if len(keys) == 1 else
                        f"{len(keys)} 个历法候选；请显式选择查看，不代表裁定。")
        self.render()

    def set_details(self, text):
        self.details.configure(state="normal")
        self.details.delete("1.0", "end")
        self.details.insert("1.0", text)
        self.details.configure(state="disabled")

    def render(self, event=None):
        for child in self.board.winfo_children():
            child.destroy()
        idx = self.scenario.current()
        if idx < 0:
            self.set_details("尚未选择查看场景。全部候选仍保存在同一课盘文件中。")
            return
        view = self.views[idx][1]
        for i in range(4):
            self.board.rowconfigure(i, weight=1, uniform="square")
            self.board.columnconfigure(i, weight=1, uniform="square")
        for r, row in enumerate(view.grid):
            for c, p in enumerate(row):
                if p is not None:
                    ttk.Button(self.board, text=palace_text(p),
                               command=lambda p=p: self.show_palace(p)).grid(
                                   row=r, column=c, sticky="nsew", padx=2, pady=2)
        a = view.record.inputs
        center = ttk.Label(self.board, anchor="center", justify="center",
                           text=f"日柱 {a.day_stem}{a.day_branch}\n月将 {a.month_general} · 占时 {a.chosen_hour}\n月建 {a.month_branch or '未知'} · 太岁 {view.record.explicit_calendar_year_branch or '未知'}\n点击宫位查看细节")
        center.grid(row=1, column=1, rowspan=2, columnspan=2, sticky="nsew")
        self.show_summary(view)

    def show_summary(self, view):
        lessons = view.lessons
        lines = ["四课（从右向左）",
                 "    ".join(f"第{x.number}课" for x in lessons),
                 "    ".join(x.general_name for x in lessons),
                 "    ".join(x.heaven_branch for x in lessons),
                 "    ".join(x.lower or "" for x in lessons), "",
                 "三传（从下向上）"]
        if not view.transmissions:
            lines.append("未裁定，暂无条件投影")
        for group in view.transmissions:
            lines.append("已定三传" if group.is_selected else f"未裁候选 {group.key}")
            for role in group.rows:
                lines.append(f"{('初','中','末')[role.number-1]}传  {role.heaven_branch}  {role.general_name}  {role.relative}")
        lines += ["", "未裁神煞规则组："]
        for group in view.marker_choices:
            lines.append(group.key + "（未裁）")
            for option in group.options:
                lines.append("  " + option.key + "：" + option.note)
        lines += ["", "未知神煞："] + [m.name + "（" + m.key + "）" for m in view.unknown_markers]
        self.set_details("\n".join(lines))

    def show_palace(self, palace):
        idx = self.scenario.current()
        if idx < 0:
            return
        view = self.views[idx][1]
        record = view.record
        payload = {"宫位": asdict(palace),
                   "确定标记": [asdict(record.marker(k)) for k in palace.common_marker_keys],
                   "条件标记（未裁）": [asdict(record.marker(k)) for k in palace.candidate_marker_keys]}
        self.set_details(palace_text(palace) + "\n\n" + json.dumps(payload, ensure_ascii=False, indent=2, default=str))

    def show_all(self):
        if self.record is not None:
            self.set_details(dumps_chart(self.record))

    def open_file(self):
        path = filedialog.askopenfilename(parent=self.root, filetypes=[("课盘 JSON","*.json"),("全部","*")])
        if path:
            self.guarded(lambda: self.install(load_chart(path)))

    def save_file(self):
        if self.record is None:
            messagebox.showinfo("尚无课盘", "请先起课或打开已有课盘。", parent=self.root)
            return
        path = filedialog.asksaveasfilename(parent=self.root, defaultextension=".json",
                                           filetypes=[("课盘 JSON","*.json")])
        if path:
            self.guarded(lambda: save_chart(path, self.record))


def main():
    root = tk.Tk()
    Desktop(root)
    root.mainloop()


if __name__ == "__main__":
    main()
