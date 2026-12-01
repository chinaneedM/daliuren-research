"""Offline Tk desktop prototype. Run: python -m daliuren.desktop."""
import json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, font as tkfont
from dataclasses import asdict
from .foundation import BRANCHES
from .transmissions import STEMS
from .chart_time import DayBoundary
from .solar_months import MonthGeneralBoundary
from .chart_file import save_chart, load_chart, dumps_chart
from .desktop_model import manual_record, civil_record, scenario_views, palace_text, palace_cell_text
from .civil_record import CivilChartBatch
from .year_life import AnnualDirection
from .seasonal_markers import Season


class Desktop:
    def __init__(self, root):
        self.root = root
        self.record = None
        self.views = ()
        root.title("大六壬 · 确定性排盘 R1")
        root.geometry("1120x800")
        root.minsize(1000, 740)
        self.palace_font = tkfont.nametofont("TkDefaultFont", root=root).copy()
        self.palace_font.configure(size=-12)
        ttk.Style(root).configure("Palace.TButton", font=self.palace_font, padding=2)
        bar = ttk.Frame(root, padding=8)
        bar.pack(fill="x")
        ttk.Button(bar, text="打开课盘 JSON", command=self.open_file).pack(side="left")
        ttk.Button(bar, text="保存新课盘 JSON", command=self.save_file).pack(side="left", padx=5)
        ttk.Button(bar, text="完整研究字段", command=self.show_all).pack(side="left")
        ttk.Button(bar, text="返回课盘摘要", command=self.return_summary).pack(side="left", padx=5)
        ttk.Button(bar, text="高级输入（年命 / 历法）", command=self.edit_advanced).pack(side="left")
        self.advanced_specs = (
            ("current_year", "当前年柱（如丙午）", None),
            ("birth_year", "出生年柱（如甲子）", None),
            ("elapsed_years", "跨年岁差（虚岁减一）", None),
            ("elapsed_mod_12", "岁差模12（0至11）", None),
            ("annual_direction", "行年方向（空为未定）", ("", *(x.value for x in AnnualDirection))),
            ("season", "手动：季节（可空）", ("", *(x.value for x in Season))),
            ("supplied_month_branch", "时间：限定月建（可空）", ("", *BRANCHES)),
            ("supplied_month_general", "时间：限定月将（可空）", ("", *BRANCHES)),
        )
        self.advanced = {key: tk.StringVar(value="") for key, _, _ in self.advanced_specs}
        self.advanced_status = tk.StringVar(value="高级输入：未填写")
        ttk.Label(root, textvariable=self.advanced_status, wraplength=1050).pack(fill="x", padx=10)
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
        self.board_holder = ttk.Frame(body)
        self.board = ttk.Frame(self.board_holder)
        self.board.grid_propagate(False)
        self.board_holder.bind("<Configure>", self.resize_board)
        right = ttk.Frame(body, padding=4)
        body.add(self.board_holder, weight=3)
        body.add(right, weight=2)
        self.roles = ttk.Frame(right)
        self.roles.pack(fill="x", pady=(0,6))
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

    def resize_board(self, event):
        side = max(1, min(event.width, event.height))
        self.board.place(relx=.5, rely=.5, anchor="center", width=side, height=side)
        # Fit the longest complete line and all five rows using measured font metrics.
        cell = side // 4 - 4
        for pixels in range(16, 7, -1):
            self.palace_font.configure(size=-pixels)
            widest = max(self.palace_font.measure(x) for x in
                         ("地盘巳 天盘戌", "五子元遁丙", "贵人 父母", "旬空 落空"))
            if widest + 14 <= cell and self.palace_font.metrics("linespace") * 5 + 14 <= cell:
                break

    def advanced_values(self, civil):
        exclude = {"season"} if civil else {"supplied_month_branch", "supplied_month_general"}
        return {k: v.get() for k, v in self.advanced.items() if k not in exclude}

    def refresh_advanced(self):
        values = [f"{label.split('（')[0]}={self.advanced[key].get()}"
                  for key, label, _ in self.advanced_specs if self.advanced[key].get()]
        self.advanced_status.set("高级输入：" + ("；".join(values) if values else "未填写"))

    def edit_advanced(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("高级输入 · 年命和历法候选")
        dialog.transient(self.root)
        dialog.grab_set()
        panel = ttk.Frame(dialog, padding=12)
        panel.pack(fill="both", expand=True)
        ttk.Label(panel, text="年柱按同一年界提供；岁差是跨年次数，不是周岁。\n留空表示未知。手动季节仅用于手动起课，时间限定仅用于时间起课。").pack(anchor="w")
        fields = ttk.Frame(panel)
        fields.pack(fill="x")
        values = self.fields(fields, [(label, choices, self.advanced[key].get())
                                      for key, label, choices in self.advanced_specs])
        def apply():
            for (key, _, _), val in zip(self.advanced_specs, values):
                self.advanced[key].set(val.get())
            self.refresh_advanced()
            dialog.destroy()
        ttk.Button(panel, text="应用输入", command=apply).pack(anchor="e")
        ttk.Button(panel, text="取消", command=dialog.destroy).pack(anchor="e")

    def run_manual(self):
        self.guarded(lambda: self.install(manual_record(
            *(x.get() for x in self.m), **self.advanced_values(False))))

    def run_civil(self):
        self.guarded(lambda: self.install(civil_record(
            *(x.get() for x in self.c), **self.advanced_values(True))))

    def return_summary(self):
        idx = self.scenario.current()
        if idx >= 0:
            self.show_summary(self.views[idx][1])

    def restore_inputs(self, record):
        a = record.inputs
        def text(value):
            return "" if value is None else str(value)
        def pillar(value):
            return "" if value is None else value.stem + value.branch
        is_civil = isinstance(record, CivilChartBatch)
        if is_civil:
            values = (a.wall_time.isoformat(sep=" "), a.timezone_key, a.day_boundary,
                      a.month_general_boundary, a.active_hour, a.fold,
                      a.current_year_branch, a.natal_branch)
            target = self.c
        else:
            values = (a.day_stem, a.day_branch, a.month_general, a.chosen_hour,
                      a.month_branch, a.current_year_branch, a.natal_branch)
            target = self.m
        for var in self.m + self.c:
            var.set("")
        for var, value in zip(target, values):
            var.set(text(value))
        for key, var in self.advanced.items():
            value = getattr(a, key, None)
            var.set(pillar(value) if key in ("current_year", "birth_year") else text(value))
        self.refresh_advanced()
        self.tabs.select(1 if is_civil else 0)

    def open_record(self, record):
        self.restore_inputs(record)
        self.install(record)
        if isinstance(record, CivilChartBatch):
            self.status.set(self.status.get() + "；读入已复算原文件历表；再次时间起课使用内置历表。")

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
        for parent in (self.board, self.roles):
            for child in parent.winfo_children():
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
                    ttk.Button(self.board, style="Palace.TButton", text=palace_cell_text(p),
                               command=lambda p=p: self.show_palace(p)).grid(
                                   row=r, column=c, sticky="nsew", padx=2, pady=2)
        a = view.record.inputs
        center = ttk.Label(self.board, anchor="center", justify="center",
                           text=f"日柱 {a.day_stem}{a.day_branch}\n月将 {a.month_general} · 占时 {a.chosen_hour}\n月建 {a.month_branch or '未知'} · 太岁 {view.record.explicit_calendar_year_branch or '未知'}\n点击宫位查看细节")
        center.grid(row=1, column=1, rowspan=2, columnspan=2, sticky="nsew")
        self.render_roles(view)
        self.show_summary(view)

    def render_roles(self, view):
        ttk.Label(self.roles, text="四课（右起第一课）").grid(row=0, column=0, columnspan=4, sticky="w")
        for c, role in enumerate(view.lessons):
            self.roles.columnconfigure(c, weight=1, uniform="lesson")
            for r, value in enumerate((f"第{role.number}课", role.general_name,
                                       role.heaven_branch, role.lower or ""), 1):
                ttk.Label(self.roles, text=value, anchor="center", relief="groove").grid(
                    row=r, column=c, sticky="ew")
        row = 5
        if view.selected_transmission is None:
            ttk.Label(self.roles, text=f"三传未裁：{len(view.transmissions)}组条件候选，详见下方").grid(
                row=row, column=0, columnspan=4, sticky="w")
        else:
            ttk.Label(self.roles, text="三传（下起初传）").grid(row=row, column=0, columnspan=4, sticky="w")
            for r, role in enumerate(view.selected_transmission.rows, row+1):
                for c, value in enumerate((("初","中","末")[role.number-1]+"传",
                                           role.heaven_branch, role.general_name, role.relative)):
                    ttk.Label(self.roles, text=value, anchor="center", relief="groove").grid(
                        row=r, column=c, sticky="ew")

    def show_summary(self, view):
        lessons = view.lessons
        a = view.record.inputs
        yl = view.record.year_life
        lines = [f"输入：{a.day_stem}{a.day_branch}日，{a.month_general}将，{a.chosen_hour}时",
                 f"岁差：{yl.distance.value if yl.distance.value is not None else '未知'}（{yl.distance.source}）"]
        if isinstance(self.record, CivilChartBatch):
            clock = self.record.clock
            lines += [f"实际本地时间：{clock.local_time.isoformat()}",
                      f"钟表时支：{clock.clock_hour_branch}；占时：{clock.selected_hour_branch}",
                      f"历表：{self.record.table.source}"]
        lines += ["", "四课（从右向左）",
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
            self.guarded(lambda: self.open_record(load_chart(path)))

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
