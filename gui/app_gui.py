# gui/app_gui.py

import tkinter as tk
from tkinter import ttk, messagebox

from controller.resep_controller import ResepController


class ResepAppGUI:
    def __init__(self, controller: ResepController):
        self._controller = controller

        # main menu
        self._root = tk.Tk()
        self._root.title("Rekomendasi Resep Ayam")
        self._root.geometry("950x650")
        self._root.minsize(900, 600)
        self._root.configure(bg="#111827")  # dark background

        self._init_style()

        # -header
        header = tk.Frame(self._root, bg="#1f2937", height=60)
        header.pack(fill="x", side="top")

        title_label = tk.Label(
            header,
            text="🍗 Chicken Recipe Recommender",
            fg="white",
            bg="#1f2937",
            font=("Segoe UI Semibold", 16),
            padx=20,
        )
        title_label.pack(side="left", pady=10)

        subtitle_label = tk.Label(
            header,
            text="Pilih rasa & cara masak sesuai selera",
            fg="#9ca3af",
            bg="#1f2937",
            font=("Segoe UI", 10),
        )
        subtitle_label.pack(side="left", pady=10)

        # main content
        main_container = tk.Frame(self._root, bg="#111827")
        main_container.pack(fill="both", expand=True, padx=15, pady=15)

        # menu yg di kiri
        left_panel = tk.Frame(main_container, bg="#111827")
        left_panel.pack(side="left", fill="y", padx=(0, 15))

        menu_card = tk.Frame(left_panel, bg="#1f2937", bd=0)
        menu_card.pack(fill="y", padx=5, pady=5)

        menu_title = tk.Label(
            menu_card,
            text="Menu",
            bg="#1f2937",
            fg="white",
            font=("Segoe UI Semibold", 12),
            pady=10,
        )
        menu_title.pack(anchor="w", padx=15)

        # tombol menu
        self._make_menu_button(
            menu_card,
            text="Tampilkan Semua Resep",
            command=self._aksi_tampilkan_semua,
        ).pack(fill="x", padx=15, pady=4)

        self._make_menu_button(
            menu_card,
            text="Pilih Rasa + Cara Masak",
            command=self._aksi_pilih_rasa,
        ).pack(fill="x", padx=15, pady=4)

        self._make_menu_button(
            menu_card,
            text="Lihat History Pencarian",
            command=self._aksi_lihat_history,
        ).pack(fill="x", padx=15, pady=4)

        # info kecil
        foot_label = tk.Label(
            menu_card,
            text="Tip: coba rasa berbeda\nuntuk eksplor menu ayammu.",
            bg="#1f2937",
            fg="#9ca3af",
            justify="left",
            font=("Segoe UI", 9),
            pady=10,
        )
        foot_label.pack(anchor="w", padx=15)

        # bagian kanan
        right_panel = tk.Frame(main_container, bg="#111827")
        right_panel.pack(side="left", fill="both", expand=True)

        content_card = tk.Frame(right_panel, bg="#111827", bd=0)
        content_card.pack(fill="both", expand=True)

        # judul konten
        self._content_title = tk.Label(
            content_card,
            text="Selamat datang 👋",
            bg="#111827",
            fg="white",
            font=("Segoe UI Semibold", 13),
            anchor="w",
        )
        self._content_title.pack(fill="x", pady=(0, 8))

        # frame border halus
        text_frame = tk.Frame(content_card, bg="#111827")
        text_frame.pack(fill="both", expand=True)

        # scrollbar
        scroll_y = tk.Scrollbar(text_frame, orient="vertical")
        scroll_y.pack(side="right", fill="y")

        # area teks
        self._text_output = tk.Text(
            text_frame,
            bg="#020617",
            fg="#e5e7eb",
            insertbackground="white",
            relief="flat",
            wrap="word",
            font=("Consolas", 10),
            yscrollcommand=scroll_y.set,
        )
        self._text_output.pack(fill="both", expand=True)
        scroll_y.config(command=self._text_output.yview)

        # info awal
        self._update_output(
            "Welcome to Chicken Recipe Recommender!\n\n"
            "- Gunakan menu di sebelah kiri untuk menampilkan semua resep\n"
            "- Atau pilih rasa + cara masak untuk rekomendasi yang lebih spesifik\n"
        )

    def _init_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TCombobox",
            fieldbackground="#020617",
            background="#020617",
            foreground="white",
            bordercolor="#4b5563",
            borderwidth=1,
            arrowcolor="white",
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", "#020617")],
            foreground=[("readonly", "white")],
        )

    def _make_menu_button(self, parent, text, command):
        btn = tk.Label(
            parent,
            text=text,
            bg="#111827",
            fg="#e5e7eb",
            font=("Segoe UI", 10),
            padx=12,
            pady=8,
            anchor="w",
            cursor="hand2",
        )

        def on_enter(e):
            btn.configure(bg="#374151")

        def on_leave(e):
            btn.configure(bg="#111827")

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn.bind("<Button-1>", lambda e: command())
        return btn

    def _aksi_tampilkan_semua(self):
        self._content_title.config(text="Semua Resep Ayam")
        self._controller.tampilkan_semua_resep_ke_queue()
        teks = self._controller.get_teks_rekomendasi_detail()
        self._update_output(teks)

    def _aksi_pilih_rasa(self):
        win = tk.Toplevel(self._root)
        win.title("Pilih Rasa & Cara Masak")
        win.geometry("400x220")
        win.configure(bg="#111827")
        win.grab_set()

        tk.Label(
            win,
            text="Pilih rasa:",
            bg="#111827",
            fg="#e5e7eb",
            font=("Segoe UI", 10),
        ).grid(row=0, column=0, padx=15, pady=(20, 5), sticky="w")

        tk.Label(
            win,
            text="Pilih cara masak:",
            bg="#111827",
            fg="#e5e7eb",
            font=("Segoe UI", 10),
        ).grid(row=1, column=0, padx=15, pady=5, sticky="w")

        rasa_var = tk.StringVar()
        cara_var = tk.StringVar()

        combo_rasa = ttk.Combobox(
            win, textvariable=rasa_var, state="readonly", width=25
        )
        combo_rasa["values"] = self._controller.get_daftar_rasa()
        combo_rasa.grid(row=0, column=1, padx=15, pady=(20, 5), sticky="w")

        combo_cara = ttk.Combobox(
            win, textvariable=cara_var, state="readonly", width=25
        )
        combo_cara.grid(row=1, column=1, padx=15, pady=5, sticky="w")

        def on_rasa_selected(event=None):
            nama_rasa = rasa_var.get()
            cara_list = self._controller.get_cara_masak_untuk_rasa(nama_rasa)
            combo_cara["values"] = cara_list
            if cara_list:
                combo_cara.current(0)

        combo_rasa.bind("<<ComboboxSelected>>", on_rasa_selected)

        def on_cari():
            nama_rasa = rasa_var.get()
            cara = cara_var.get()
            if not nama_rasa or not cara:
                messagebox.showwarning(
                    "Peringatan", "Silakan pilih rasa dan cara masak terlebih dahulu."
                )
                return

            self._content_title.config(
                text=f"Rekomendasi: {nama_rasa} – {cara}"
            )
            self._controller.cari_rekomendasi(nama_rasa, cara)
            teks = self._controller.get_teks_rekomendasi_detail()
            self._update_output(teks)
            win.destroy()

        btn_cari = tk.Button(
            win,
            text="Cari Resep",
            command=on_cari,
            bg="#facc15",
            fg="#1f2937",
            activebackground="#eab308",
            activeforeground="#111827",
            relief="flat",
            padx=15,
            pady=5,
            font=("Segoe UI Semibold", 10),
            cursor="hand2",
        )
        btn_cari.grid(row=2, column=0, columnspan=2, pady=20)

        # default pilihan rasa
        daftar_rasa = self._controller.get_daftar_rasa()
        if daftar_rasa:
            combo_rasa.current(0)
            on_rasa_selected()

    def _aksi_lihat_history(self):
        history = self._controller.get_history_pencarian()
        self._content_title.config(text="History Pencarian")

        if not history:
            self._update_output("Belum ada history pencarian.")
            return

        lines = ["History Pencarian (dari awal ke akhir):\n"]
        for i, (rasa, cara) in enumerate(history, start=1):
            lines.append(f"{i}. Rasa: {rasa}, Cara masak: {cara}")

        self._update_output("\n".join(lines))

    def _update_output(self, teks: str):
        self._text_output.delete("1.0", tk.END)
        self._text_output.insert(tk.END, teks)

    def run(self):
        self._root.mainloop()
