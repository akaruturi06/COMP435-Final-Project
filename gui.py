import tkinter as tk
from tkinter import ttk, messagebox

class StartScreen:
    def __init__(self, root, algorithm_names, on_run, default_password="hello123",
                 default_iterations="1, 1000, 10000, 10000000"):
        self.root = root
        self.on_run = on_run
        root.title("Hash Algorithm Tester")
        root.minsize(300, 0)
        root.columnconfigure(0, weight=1)

        # password
        ttk.Label(root, text="Password to hash:").grid(row=0, column=0, sticky="w", padx=12, pady=(12, 2))
        self.password_var = tk.StringVar(value=default_password)
        ttk.Entry(root, textvariable=self.password_var).grid(row=1, column=0, sticky="ew", padx=12)

        # iteration counts
        ttk.Label(root, text="Iteration counts (separate with commas, spaces, or new lines):") \
            .grid(row=2, column=0, sticky="w", padx=12, pady=(12, 2))
        self.iter_text = tk.Text(root, height=6, wrap="word")
        self.iter_text.insert("1.0", default_iterations)
        self.iter_text.grid(row=3, column=0, sticky="ew", padx=12)

        # algorithm checkboxes
        COLUMNS = 3
        box = ttk.LabelFrame(root, text="Algorithms")
        box.grid(row=4, column=0, sticky="ew", padx=12, pady=12)
        self.algo_vars = {}
        for i, name in enumerate(algorithm_names):
            var = tk.BooleanVar(value=True)
            ttk.Checkbutton(box, text=name, variable=var).grid(
                row=i // COLUMNS, column=i % COLUMNS, sticky="w", padx=8, pady=2)
            self.algo_vars[name] = var

        for c in range(COLUMNS):
            box.columnconfigure(c, weight=1)   

        # note about generation time
        ttk.Label(root, text="Note: the iterations graph may take a moment to generate.",
                  foreground="gray").grid(row=5, column=0, sticky="w", padx=12)

        # run button, bottom right
        self.run_btn = ttk.Button(root, text="Run", command=self._run_clicked)
        self.run_btn.grid(row=6, column=0, sticky="e", padx=12, pady=12)

    def _parse_iterations(self):
        raw = self.iter_text.get("1.0", "end").replace(",", " ").split()
        counts = sorted({int(x) for x in raw})
        if not counts or counts[0] < 1:
            raise ValueError
        return counts

    def _run_clicked(self):
        password = self.password_var.get()
        if not password:
            messagebox.showerror("Missing password", "Please enter a password.")
            return
        try:
            counts = self._parse_iterations()
        except ValueError:
            messagebox.showerror("Bad iteration counts", "Enter positive whole numbers, e.g. 1, 10, 100.")
            return
        chosen = [n for n, v in self.algo_vars.items() if v.get()]
        if not chosen:
            messagebox.showerror("No algorithms", "Select at least one algorithm.")
            return

        self.run_btn.config(state="disabled")
        self.root.update()   # show the disabled button right away
        try:
            self.on_run(password, counts, chosen)
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            self.run_btn.config(state="normal")


def open_start_screen(algorithm_names, on_run, **defaults):
    """Opens the start screen and keeps it open until the window is closed."""
    root = tk.Tk()
    StartScreen(root, algorithm_names, on_run, **defaults)
    root.mainloop()