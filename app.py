import tkinter as tk
from tkinter import ttk

from savings import calculate_savings, format_rupiah, parse_amount


class SavingsCalculatorApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Kalkulator Target Tabungan")
        self.root.minsize(420, 580)
        self.root.configure(background="#F1F6F3")
        self._center_window(500, 650)

        self.target_var = tk.StringVar(value="5.000.000")
        self.current_var = tk.StringVar(value="0")
        self.months_var = tk.StringVar(value="6")
        self.error_var = tk.StringVar()
        self.remaining_var = tk.StringVar(value="—")
        self.daily_var = tk.StringVar(value="—")
        self.monthly_var = tk.StringVar(value="—")
        self.progress_text_var = tk.StringVar(value="Progres tabungan: 0%")

        self._configure_styles()
        self._build_window()
        self.root.bind("<Return>", lambda _event: self.calculate())

    def _center_window(self, width, height):
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = max((screen_width - width) // 2, 0)
        y = max((screen_height - height) // 2, 0)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def _configure_styles(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("App.TFrame", background="#F1F6F3")
        style.configure("Card.TFrame", background="#FFFFFF")
        style.configure(
            "Title.TLabel",
            background="#F1F6F3",
            foreground="#174D37",
            font=("Segoe UI", 22, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#F1F6F3",
            foreground="#52645A",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Field.TLabel",
            background="#FFFFFF",
            foreground="#263A30",
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "ResultHeading.TLabel",
            background="#FFFFFF",
            foreground="#52645A",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Result.TLabel",
            background="#FFFFFF",
            foreground="#174D37",
            font=("Segoe UI", 15, "bold"),
        )
        style.configure(
            "Note.TLabel",
            background="#F1F6F3",
            foreground="#52645A",
            font=("Segoe UI", 9),
        )
        style.configure(
            "Primary.TButton",
            background="#198754",
            foreground="#FFFFFF",
            font=("Segoe UI", 11, "bold"),
            padding=(12, 10),
        )
        style.map(
            "Primary.TButton",
            background=[("active", "#146C43"), ("pressed", "#115C39")],
        )
        style.configure(
            "Savings.Horizontal.TProgressbar",
            troughcolor="#DCE8E0",
            background="#198754",
        )

    def _build_window(self):
        page = ttk.Frame(self.root, style="App.TFrame", padding=28)
        page.pack(fill="both", expand=True)

        ttk.Label(
            page,
            text="Target Tabungan",
            style="Title.TLabel",
        ).pack(anchor="w")
        ttk.Label(
            page,
            text="Rencanakan setoran harian dan bulananmu.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 20))

        card = ttk.Frame(page, style="Card.TFrame", padding=22)
        card.pack(fill="x")

        self._add_field(card, "Target tabungan (Rp)", self.target_var, 0)
        self._add_field(card, "Tabungan saat ini (Rp)", self.current_var, 2)
        self._add_field(card, "Jangka waktu (bulan)", self.months_var, 4)

        ttk.Button(
            card,
            text="Hitung target",
            style="Primary.TButton",
            command=self.calculate,
        ).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(18, 8))
        card.columnconfigure(0, weight=1)

        ttk.Label(
            page,
            textvariable=self.error_var,
            foreground="#B42318",
            background="#F1F6F3",
            wraplength=430,
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(8, 0))

        results = ttk.Frame(page, style="Card.TFrame", padding=22)
        results.pack(fill="x", pady=(12, 0))
        ttk.Label(
            results,
            text="Sisa target",
            style="ResultHeading.TLabel",
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(
            results,
            textvariable=self.remaining_var,
            style="Result.TLabel",
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(2, 14))

        ttk.Label(
            results,
            text="Setoran harian",
            style="ResultHeading.TLabel",
        ).grid(row=2, column=0, sticky="w")
        ttk.Label(
            results,
            text="Setoran bulanan",
            style="ResultHeading.TLabel",
        ).grid(row=2, column=1, sticky="w", padx=(12, 0))
        ttk.Label(
            results,
            textvariable=self.daily_var,
            style="Result.TLabel",
        ).grid(row=3, column=0, sticky="w", pady=(2, 0))
        ttk.Label(
            results,
            textvariable=self.monthly_var,
            style="Result.TLabel",
        ).grid(row=3, column=1, sticky="w", padx=(12, 0), pady=(2, 0))
        results.columnconfigure(0, weight=1)
        results.columnconfigure(1, weight=1)

        ttk.Label(
            page,
            textvariable=self.progress_text_var,
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(18, 6))
        self.progress_bar = ttk.Progressbar(
            page,
            maximum=100,
            style="Savings.Horizontal.TProgressbar",
        )
        self.progress_bar.pack(fill="x")
        ttk.Label(
            page,
            text="Perhitungan memakai 30 hari per bulan dan setoran dibulatkan ke atas.",
            style="Note.TLabel",
            wraplength=430,
        ).pack(anchor="w", pady=(12, 0))

    @staticmethod
    def _add_field(parent, label, variable, row):
        ttk.Label(parent, text=label, style="Field.TLabel").grid(
            row=row, column=0, sticky="w", pady=(0, 6)
        )
        ttk.Entry(
            parent,
            textvariable=variable,
            font=("Segoe UI", 11),
        ).grid(row=row + 1, column=0, sticky="ew", ipady=6, pady=(0, 12))

    def calculate(self):
        try:
            target = parse_amount(self.target_var.get())
            current = parse_amount(self.current_var.get() or "0")
            months_text = self.months_var.get().strip()
            if not months_text.isdigit():
                raise ValueError("Jangka waktu harus berupa angka bulan.")

            plan = calculate_savings(target, current, int(months_text))
        except ValueError as error:
            self.error_var.set(str(error))
            return

        self.error_var.set("")
        self.remaining_var.set(format_rupiah(plan.remaining))
        self.daily_var.set(f"{format_rupiah(plan.daily)} / hari")
        self.monthly_var.set(f"{format_rupiah(plan.monthly)} / bulan")
        progress = current / target * 100
        self.progress_bar["value"] = min(progress, 100)
        self.progress_text_var.set(f"Progres tabungan: {progress:.0f}%")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    SavingsCalculatorApp().run()
