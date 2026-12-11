import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
import backend_gudang as bg

TEAL_PRIMARY = "#1C9891"
TEAL_DARK = "#157A74"
TEAL_CARD = "#2BA69F"
TEAL_SOFT = "#E3F5F4"
BG_WHITE = "#FFFFFF"
BG_SUBTLE = "#F7FAFA"
NAVY_TEXT = "#141D38"
GRAY_MUTED = "#8A94A6"
BORDER_LIGHT = "#E6ECEF"
BAR_BLUE = "#D2EEF3"
YELLOW_ACCENT = "#F4D046"
YELLOW_HOVER = "#E5BF32"

ctk.set_appearance_mode("Light")


class AplikasiGudangPinHome(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("GudangKu — Sistem Manajemen Inventaris Baju")
        self.geometry("1200x730")
        self.minsize(1100, 680)
        self.configure(fg_color=TEAL_PRIMARY)

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.kode_terpilih = None
        self._atur_style_tabel()
        self._bangun_sidebar()
        self._bangun_panel_putih()
        self.pilih_halaman("inventaris")
        self.refresh_semua_tampilan()

    def _atur_style_tabel(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Pin.Treeview", background=BG_WHITE, foreground=NAVY_TEXT, fieldbackground=BG_WHITE, borderwidth=0, rowheight=34, font=("Segoe UI", 10))
        style.configure("Pin.Treeview.Heading", background=BG_SUBTLE, foreground=GRAY_MUTED, relief="flat", borderwidth=0, font=("Segoe UI", 9, "bold"))
        style.map("Pin.Treeview", background=[("selected", TEAL_SOFT)], foreground=[("selected", NAVY_TEXT)])

    def _bangun_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=235, fg_color=TEAL_PRIMARY, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_rowconfigure(5, weight=1)
        self.sidebar.grid_columnconfigure(0, weight=1)

        brand_box = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand_box.grid(row=0, column=0, padx=24, pady=(28, 30), sticky="w")
        ctk.CTkLabel(brand_box, text="G", width=32, height=32, corner_radius=10, fg_color=BG_WHITE, text_color=TEAL_PRIMARY, font=ctk.CTkFont(size=16, weight="bold")).pack(side="left", padx=(0, 10))
        ctk.CTkLabel(brand_box, text="GudangKu", font=ctk.CTkFont(size=20, weight="bold"), text_color=BG_WHITE).pack(side="left")

        self.nav_items = {}
        for idx, (key, label) in enumerate([("inventaris", "  Inventaris Gudang"), ("queue", "  Antrean QC (FIFO)"), ("stack", "  Riwayat & Undo")], start=1):
            wrap = ctk.CTkFrame(self.sidebar, fg_color="transparent", height=44)
            wrap.grid(row=idx, column=0, sticky="ew", pady=4)
            wrap.grid_columnconfigure(0, weight=1)
            conn = ctk.CTkFrame(wrap, width=24, height=42, corner_radius=0, fg_color="transparent")
            conn.place(relx=1.0, rely=0.5, anchor="e")
            btn = ctk.CTkButton(wrap, text=label, height=42, corner_radius=21, anchor="w", font=ctk.CTkFont(size=13, weight="bold"), fg_color="transparent", text_color=BG_WHITE, hover_color=TEAL_DARK, command=lambda k=key: self.pilih_halaman(k))
            btn.grid(row=0, column=0, padx=(18, 12), sticky="ew")
            self.nav_items[key] = (btn, conn)

        promo = ctk.CTkFrame(self.sidebar, fg_color=TEAL_CARD, corner_radius=18)
        promo.grid(row=6, column=0, padx=20, pady=(10, 24), sticky="ew")

        self.lbl_side_title = ctk.CTkLabel(promo, text="5 Jenis Barang", font=ctk.CTkFont(size=15, weight="bold"), text_color=BG_WHITE)
        self.lbl_side_title.pack(anchor="w", padx=16, pady=(18, 0))
        self.lbl_side_sub = ctk.CTkLabel(promo, text="Total 95 unit stok aktif\nsiap dikelola di gudang.", justify="left", font=ctk.CTkFont(size=11), text_color=TEAL_SOFT)
        self.lbl_side_sub.pack(anchor="w", padx=16, pady=(2, 12))
        ctk.CTkButton(promo, text="+ Barang Baru", height=34, corner_radius=17, fg_color=YELLOW_ACCENT, hover_color=YELLOW_HOVER, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"), command=self.buka_modal_tambah_barang).pack(fill="x", padx=16, pady=(0, 16))

    def _bangun_panel_putih(self):
        self.white_shell = ctk.CTkFrame(self, fg_color=BG_WHITE, corner_radius=28)
        self.white_shell.grid(row=0, column=1, sticky="nsew", padx=(0, 14), pady=14)
        self.white_shell.grid_columnconfigure(0, weight=1)
        self.white_shell.grid_rowconfigure(1, weight=1)

        topbar = ctk.CTkFrame(self.white_shell, fg_color="transparent", height=54)
        topbar.grid(row=0, column=0, sticky="ew", padx=28, pady=(18, 6))
        topbar.grid_columnconfigure(0, weight=1)

        search_wrap = ctk.CTkFrame(topbar, fg_color=BG_SUBTLE, corner_radius=14, height=38)
        search_wrap.grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(search_wrap, text="Cari:", font=ctk.CTkFont(size=12, weight="bold"), text_color=GRAY_MUTED).pack(side="left", padx=(14, 4))

        self.entry_search = ctk.CTkEntry(search_wrap, placeholder_text="Ketik nama, kategori, atau kode barang...", width=265, height=34, border_width=0, fg_color="transparent", text_color=NAVY_TEXT, font=ctk.CTkFont(size=12))
        self.entry_search.pack(side="left", padx=4)
        self.entry_search.bind("<Return>", lambda e: self.aksi_cari())

        self.opt_search_mode = ctk.CTkOptionMenu(search_wrap, values=["Linear Search", "Binary Search"], width=125, height=28, corner_radius=10, fg_color=BG_WHITE, button_color=TEAL_SOFT, button_hover_color=BAR_BLUE, text_color=NAVY_TEXT, font=ctk.CTkFont(size=11, weight="bold"))
        self.opt_search_mode.set("Linear Search")
        self.opt_search_mode.pack(side="left", padx=4)

        ctk.CTkButton(search_wrap, text="Cari", width=64, height=28, corner_radius=10, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=11, weight="bold"), command=self.aksi_cari).pack(side="left", padx=(4, 4))
        ctk.CTkButton(search_wrap, text="Reset", width=56, height=28, corner_radius=10, fg_color="transparent", hover_color=BORDER_LIGHT, text_color=GRAY_MUTED, font=ctk.CTkFont(size=11, weight="bold"), command=self.aksi_reset).pack(side="left", padx=(0, 8))

        profile_box = ctk.CTkFrame(topbar, fg_color="transparent")
        profile_box.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(profile_box, text="Septian • Admin Gudang", font=ctk.CTkFont(size=12, weight="bold"), text_color=NAVY_TEXT).pack(side="left", padx=(0, 10))
        ctk.CTkLabel(profile_box, text="S", width=34, height=34, corner_radius=17, fg_color=TEAL_PRIMARY, text_color=BG_WHITE, font=ctk.CTkFont(size=13, weight="bold")).pack(side="left")

        self.page_inv = ctk.CTkFrame(self.white_shell, fg_color="transparent")
        self.page_qc = ctk.CTkFrame(self.white_shell, fg_color="transparent")
        self.page_stack = ctk.CTkFrame(self.white_shell, fg_color="transparent")

        self._bangun_halaman_inventaris()
        self._bangun_halaman_qc()
        self._bangun_halaman_stack()

    def _bangun_halaman_inventaris(self):
        self.page_inv.grid_columnconfigure(0, weight=1)
        self.page_inv.grid_rowconfigure(3, weight=1)

        title_row = ctk.CTkFrame(self.page_inv, fg_color="transparent")
        title_row.grid(row=0, column=0, sticky="ew", padx=28, pady=(6, 4))
        title_row.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(title_row, text="Inventaris Gudang", font=ctk.CTkFont(size=24, weight="bold"), text_color=NAVY_TEXT).grid(row=0, column=0, sticky="w")
        ctk.CTkButton(title_row, text="+ Tambah Barang", height=38, width=155, corner_radius=19, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=12, weight="bold"), command=self.buka_modal_tambah_barang).grid(row=0, column=1, sticky="e")

        filter_row = ctk.CTkFrame(self.page_inv, fg_color="transparent")
        filter_row.grid(row=1, column=0, sticky="ew", padx=28, pady=(2, 8))
        filter_row.grid_columnconfigure(0, weight=1)

        sort_box = ctk.CTkFrame(filter_row, fg_color="transparent")
        sort_box.grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(sort_box, text="Urutkan:", font=ctk.CTkFont(size=12, weight="bold"), text_color=GRAY_MUTED).pack(side="left", padx=(0, 8))

        self.opt_sort_key = ctk.CTkOptionMenu(sort_box, values=["stok", "harga", "nama", "kode"], width=95, height=30, corner_radius=10, fg_color=BG_SUBTLE, button_color=TEAL_SOFT, button_hover_color=BAR_BLUE, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"))
        self.opt_sort_key.set("stok")
        self.opt_sort_key.pack(side="left", padx=4)

        self.opt_sort_dir = ctk.CTkOptionMenu(sort_box, values=["Ascending", "Descending"], width=115, height=30, corner_radius=10, fg_color=BG_SUBTLE, button_color=TEAL_SOFT, button_hover_color=BAR_BLUE, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"))
        self.opt_sort_dir.set("Ascending")
        self.opt_sort_dir.pack(side="left", padx=4)

        self.opt_sort_algo = ctk.CTkOptionMenu(sort_box, values=["Bubble Sort", "Selection Sort"], width=130, height=30, corner_radius=10, fg_color=BG_SUBTLE, button_color=TEAL_SOFT, button_hover_color=BAR_BLUE, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"))
        self.opt_sort_algo.set("Bubble Sort")
        self.opt_sort_algo.pack(side="left", padx=4)

        ctk.CTkButton(sort_box, text="Terapkan", width=85, height=30, corner_radius=15, fg_color=TEAL_SOFT, hover_color=BAR_BLUE, text_color=TEAL_PRIMARY, font=ctk.CTkFont(size=12, weight="bold"), command=self.aksi_urutkan).pack(side="left", padx=6)

        legend_box = ctk.CTkFrame(filter_row, fg_color="transparent")
        legend_box.grid(row=0, column=1, sticky="e")
        ctk.CTkLabel(legend_box, text="●", text_color=YELLOW_ACCENT, font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 4))
        ctk.CTkLabel(legend_box, text="Stok Terendah", text_color=GRAY_MUTED, font=ctk.CTkFont(size=11, weight="bold")).pack(side="left", padx=(0, 14))
        ctk.CTkLabel(legend_box, text="●", text_color=BAR_BLUE, font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 4))
        ctk.CTkLabel(legend_box, text="Stok Normal", text_color=GRAY_MUTED, font=ctk.CTkFont(size=11, weight="bold")).pack(side="left")

        self.chart_canvas = tk.Canvas(self.page_inv, height=185, bg=BG_WHITE, highlightthickness=0)
        self.chart_canvas.grid(row=2, column=0, sticky="ew", padx=28, pady=(0, 8))
        self.chart_canvas.bind("<Configure>", lambda e: self.gambar_grafik_stok())

        bottom = ctk.CTkFrame(self.page_inv, fg_color="transparent")
        bottom.grid(row=3, column=0, sticky="nsew", padx=28, pady=(4, 22))
        bottom.grid_columnconfigure(0, weight=1)
        bottom.grid_rowconfigure(1, weight=1)

        left_head = ctk.CTkFrame(bottom, fg_color="transparent")
        left_head.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        left_head.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(left_head, text="Daftar Barang & Kelola Stok", font=ctk.CTkFont(size=16, weight="bold"), text_color=NAVY_TEXT).grid(row=0, column=0, sticky="w")

        quick = ctk.CTkFrame(left_head, fg_color="transparent")
        quick.grid(row=0, column=1, sticky="e")
        self.entry_qty_aksi = ctk.CTkEntry(quick, placeholder_text="Jml", width=58, height=28, corner_radius=10, border_color=BORDER_LIGHT, fg_color=BG_SUBTLE, text_color=NAVY_TEXT)
        self.entry_qty_aksi.pack(side="left", padx=4)
        ctk.CTkButton(quick, text="+ Masuk", width=72, height=28, corner_radius=14, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=11, weight="bold"), command=lambda: self.aksi_ubah_stok("masuk")).pack(side="left", padx=3)
        ctk.CTkButton(quick, text="- Keluar", width=72, height=28, corner_radius=14, fg_color=YELLOW_ACCENT, hover_color=YELLOW_HOVER, text_color=NAVY_TEXT, font=ctk.CTkFont(size=11, weight="bold"), command=lambda: self.aksi_ubah_stok("keluar")).pack(side="left", padx=3)
        ctk.CTkButton(quick, text="Hapus", width=62, height=28, corner_radius=14, fg_color=BG_SUBTLE, hover_color=BORDER_LIGHT, text_color=GRAY_MUTED, font=ctk.CTkFont(size=11, weight="bold"), command=self.aksi_hapus_barang).pack(side="left", padx=(3, 0))

        table_wrap = ctk.CTkFrame(bottom, fg_color=BG_WHITE, corner_radius=16, border_width=1, border_color=BORDER_LIGHT)
        table_wrap.grid(row=1, column=0, sticky="nsew")
        table_wrap.grid_columnconfigure(0, weight=1)
        table_wrap.grid_rowconfigure(0, weight=1)

        self.tree_inv = ttk.Treeview(table_wrap, columns=("kode", "nama", "kategori", "status", "harga", "stok"), show="headings", style="Pin.Treeview", height=6)
        for col, teks, lebar, pos in [("kode", "Kode", 95, "center"), ("nama", "Nama Barang", 310, "w"), ("kategori", "Kategori", 130, "center"), ("status", "Status", 110, "center"), ("harga", "Harga Satuan", 140, "e"), ("stok", "Stok", 90, "center")]:
            self.tree_inv.heading(col, text=teks)
            self.tree_inv.column(col, width=lebar, anchor=pos)
        self.tree_inv.grid(row=0, column=0, sticky="nsew", padx=8, pady=8)
        self.tree_inv.bind("<<TreeviewSelect>>", self.saat_baris_dipilih)

        alert = ctk.CTkFrame(bottom, fg_color=BAR_BLUE, corner_radius=20, width=230)
        alert.grid(row=0, column=1, rowspan=2, sticky="nsew")
        alert.grid_propagate(False)
        self.lbl_alert_title = ctk.CTkLabel(alert, text="Stok Menipis!", font=ctk.CTkFont(size=17, weight="bold"), text_color=NAVY_TEXT)
        self.lbl_alert_title.pack(anchor="w", padx=20, pady=(22, 6))
        self.lbl_alert_desc = ctk.CTkLabel(alert, text="Terdapat barang dengan\nstok di bawah 10 unit.\nSegera lakukan restock.", justify="left", font=ctk.CTkFont(size=12), text_color="#3B5266")
        self.lbl_alert_desc.pack(anchor="w", padx=20, pady=(0, 16))
        ctk.CTkButton(alert, text="Cek Stok Terendah", height=36, corner_radius=18, fg_color=YELLOW_ACCENT, hover_color=YELLOW_HOVER, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"), command=self.aksi_sorot_stok_menipis).pack(anchor="w", padx=20)

        deco = ctk.CTkFrame(alert, height=36, corner_radius=12, fg_color=TEAL_PRIMARY)
        deco.pack(side="bottom", fill="x", padx=16, pady=16)
        self.lbl_deco_info = ctk.CTkLabel(deco, text="Antrean QC: 0 Paket", font=ctk.CTkFont(size=11, weight="bold"), text_color=BG_WHITE)
        self.lbl_deco_info.place(relx=0.5, rely=0.5, anchor="center")

    def _bangun_halaman_qc(self):
        self.page_qc.grid_columnconfigure(1, weight=1)
        self.page_qc.grid_rowconfigure(1, weight=1)
        ctk.CTkLabel(self.page_qc, text="Antrean Penerimaan QC (Queue FIFO)", font=ctk.CTkFont(size=24, weight="bold"), text_color=NAVY_TEXT).grid(row=0, column=0, columnspan=2, sticky="w", padx=28, pady=(6, 14))

        card_in = ctk.CTkFrame(self.page_qc, width=320, fg_color=BG_SUBTLE, corner_radius=20)
        card_in.grid(row=1, column=0, sticky="nsew", padx=(28, 14), pady=(0, 22))
        card_in.grid_propagate(False)
        ctk.CTkLabel(card_in, text="Input Kiriman Supplier", font=ctk.CTkFont(size=16, weight="bold"), text_color=NAVY_TEXT).pack(anchor="w", padx=20, pady=(20, 2))
        ctk.CTkLabel(card_in, text="Masuk ke ekor antrean (Enqueue).", font=ctk.CTkFont(size=11), text_color=GRAY_MUTED).pack(anchor="w", padx=20, pady=(0, 14))

        self.qc_kode = self._buat_input_bersih(card_in, "Kode Barang (misal: BRG-007)")
        self.qc_nama = self._buat_input_bersih(card_in, "Nama Barang")
        self.qc_kategori = self._buat_input_bersih(card_in, "Kategori")
        self.qc_jumlah = self._buat_input_bersih(card_in, "Jumlah Unit")
        self.qc_harga = self._buat_input_bersih(card_in, "Harga Satuan (Rp)")
        ctk.CTkButton(card_in, text="Masukkan ke Antrean QC", height=40, corner_radius=20, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=12, weight="bold"), command=self.aksi_enqueue_qc).pack(fill="x", padx=20, pady=(16, 20))

        card_list = ctk.CTkFrame(self.page_qc, fg_color=BG_WHITE, corner_radius=20, border_width=1, border_color=BORDER_LIGHT)
        card_list.grid(row=1, column=1, sticky="nsew", padx=(0, 28), pady=(0, 22))
        card_list.grid_columnconfigure(0, weight=1)
        card_list.grid_rowconfigure(1, weight=1)
        ctk.CTkLabel(card_list, text="Daftar Antrean Pemeriksaan (First-In, First-Out)", font=ctk.CTkFont(size=15, weight="bold"), text_color=NAVY_TEXT).grid(row=0, column=0, sticky="w", padx=20, pady=(18, 8))

        self.tree_qc = ttk.Treeview(card_list, columns=("posisi", "waktu", "kode", "nama", "jumlah", "harga"), show="headings", style="Pin.Treeview")
        for col, teks, lebar, pos in [("posisi", "Urutan FIFO", 130, "center"), ("waktu", "Waktu Tiba", 90, "center"), ("kode", "Kode", 90, "center"), ("nama", "Nama Barang", 200, "w"), ("jumlah", "Jumlah", 75, "center"), ("harga", "Harga Satuan", 115, "e")]:
            self.tree_qc.heading(col, text=teks)
            self.tree_qc.column(col, width=lebar, anchor=pos)
        self.tree_qc.grid(row=1, column=0, sticky="nsew", padx=14, pady=6)

        btn_row = ctk.CTkFrame(card_list, fg_color="transparent")
        btn_row.grid(row=2, column=0, sticky="ew", padx=20, pady=(8, 18))
        btn_row.grid_columnconfigure((0, 1), weight=1)
        ctk.CTkButton(btn_row, text="Lolos QC -> Masuk Gudang (Dequeue)", height=40, corner_radius=20, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=12, weight="bold"), command=lambda: self.aksi_dequeue_qc(True)).grid(row=0, column=0, padx=(0, 6), sticky="ew")
        ctk.CTkButton(btn_row, text="Tolak QC -> Kembalikan (Dequeue)", height=40, corner_radius=20, fg_color=YELLOW_ACCENT, hover_color=YELLOW_HOVER, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"), command=lambda: self.aksi_dequeue_qc(False)).grid(row=0, column=1, padx=(6, 0), sticky="ew")

    def _bangun_halaman_stack(self):
        self.page_stack.grid_columnconfigure(0, weight=1)
        self.page_stack.grid_rowconfigure(1, weight=1)
        top_st = ctk.CTkFrame(self.page_stack, fg_color="transparent")
        top_st.grid(row=0, column=0, sticky="ew", padx=28, pady=(6, 14))
        top_st.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(top_st, text="Riwayat Transaksi & Undo (Stack LIFO)", font=ctk.CTkFont(size=24, weight="bold"), text_color=NAVY_TEXT).grid(row=0, column=0, sticky="w")
        ctk.CTkButton(top_st, text="UNDO Transaksi Terakhir (POP)", height=38, width=225, corner_radius=19, fg_color=YELLOW_ACCENT, hover_color=YELLOW_HOVER, text_color=NAVY_TEXT, font=ctk.CTkFont(size=12, weight="bold"), command=self.aksi_undo).grid(row=0, column=1, sticky="e")

        card_st = ctk.CTkFrame(self.page_stack, fg_color=BG_WHITE, corner_radius=20, border_width=1, border_color=BORDER_LIGHT)
        card_st.grid(row=1, column=0, sticky="nsew", padx=28, pady=(0, 22))
        card_st.grid_columnconfigure(0, weight=1)
        card_st.grid_rowconfigure(0, weight=1)

        self.tree_stack = ttk.Treeview(card_st, columns=("posisi", "waktu", "aksi", "kode", "nama", "jumlah"), show="headings", style="Pin.Treeview")
        for col, teks, lebar, pos in [("posisi", "Posisi Stack", 140, "center"), ("waktu", "Waktu", 110, "center"), ("aksi", "Jenis Aksi", 140, "center"), ("kode", "Kode Barang", 120, "center"), ("nama", "Nama Barang", 300, "w"), ("jumlah", "Jumlah Unit", 110, "center")]:
            self.tree_stack.heading(col, text=teks)
            self.tree_stack.column(col, width=lebar, anchor=pos)
        self.tree_stack.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)

    def _buat_input_bersih(self, parent, placeholder):
        entry = ctk.CTkEntry(parent, placeholder_text=placeholder, height=36, corner_radius=12, border_width=1, border_color=BORDER_LIGHT, fg_color=BG_WHITE, text_color=NAVY_TEXT)
        entry.pack(fill="x", padx=20, pady=5)
        return entry

    def buka_modal_tambah_barang(self):
        modal = ctk.CTkToplevel(self)
        modal.title("Tambah Barang Baru")
        modal.geometry("400x410")
        modal.resizable(False, False)
        modal.configure(fg_color=BG_WHITE)
        modal.grab_set()
        modal.focus()

        ctk.CTkLabel(modal, text="Tambah Barang ke Gudang", font=ctk.CTkFont(size=18, weight="bold"), text_color=NAVY_TEXT).pack(anchor="w", padx=24, pady=(22, 4))
        ctk.CTkLabel(modal, text="Data otomatis dicatat ke Stack riwayat.", font=ctk.CTkFont(size=12), text_color=GRAY_MUTED).pack(anchor="w", padx=24, pady=(0, 14))

        e_kode = self._buat_input_bersih(modal, "Kode Barang (misal: BRG-006)")
        e_nama = self._buat_input_bersih(modal, "Nama Barang Lengkap")
        e_kat = self._buat_input_bersih(modal, "Kategori")
        e_stok = self._buat_input_bersih(modal, "Stok Awal (angka)")
        e_harga = self._buat_input_bersih(modal, "Harga Satuan Rp (angka)")

        def simpan():
            try:
                kode, nama, kat = e_kode.get().strip(), e_nama.get().strip(), e_kat.get().strip()
                stok, harga = int(e_stok.get().strip()), int(e_harga.get().strip())
                if not kode or not nama or not kat:
                    messagebox.showwarning("Peringatan", "Semua kolom wajib diisi.", parent=modal)
                    return
                sukses, pesan = bg.tambah_barang(kode, nama, kat, stok, harga)
                if sukses:
                    modal.destroy()
                    self.refresh_semua_tampilan()
                    messagebox.showinfo("Berhasil", pesan)
                else:
                    messagebox.showerror("Gagal", pesan, parent=modal)
            except ValueError:
                messagebox.showerror("Input Salah", "Stok dan Harga harus berupa angka bulat.", parent=modal)

        ctk.CTkButton(modal, text="Simpan Barang", height=40, corner_radius=20, fg_color=TEAL_PRIMARY, hover_color=TEAL_DARK, font=ctk.CTkFont(size=13, weight="bold"), command=simpan).pack(fill="x", padx=24, pady=(16, 20))

    def gambar_grafik_stok(self, data_kustom=None):
        c = self.chart_canvas
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        if w < 100 or h < 80:
            return

        data = bg.ambil_semua_barang() if data_kustom is None else data_kustom
        if not data:
            c.create_text(w // 2, h // 2, text="Tidak ada data untuk ditampilkan.", fill=GRAY_MUTED, font=("Segoe UI", 11))
            return

        items = data[:12]
        max_stok = max(max(b["stok"] for b in items), 1)
        min_stok = min(b["stok"] for b in items)
        pad_l, pad_r, pad_t, pad_b = 48, 24, 42, 26
        plot_h, plot_w = h - pad_t - pad_b, w - pad_l - pad_r

        for step in range(4):
            val = int(max_stok * (3 - step) / 3)
            y = pad_t + (plot_h * step / 3)
            c.create_line(pad_l, y, w - pad_r, y, fill="#F0F4F6", width=1)
            c.create_text(pad_l - 10, y, text=str(val), anchor="e", fill=GRAY_MUTED, font=("Segoe UI", 9))

        slot_w = plot_w / len(items)
        bar_w = min(26, slot_w * 0.48)
        callout = None

        for idx, item in enumerate(items):
            cx = pad_l + slot_w * (idx + 0.5)
            bar_h = max(8, (item["stok"] / max_stok) * plot_h)
            x1, x2 = cx - bar_w / 2, cx + bar_w / 2
            y1, y2 = pad_t + plot_h - bar_h, pad_t + plot_h
            is_hi = (self.kode_terpilih == item["kode"]) or (self.kode_terpilih is None and item["stok"] == min_stok)
            warna = YELLOW_ACCENT if is_hi else BAR_BLUE
            r = min(8, bar_w / 2, bar_h / 2)
            c.create_rectangle(x1, y1 + r, x2, y2, fill=warna, outline="")
            c.create_oval(x1, y1, x2, y1 + 2 * r, fill=warna, outline="")
            c.create_text(cx, y2 + 14, text=item["kode"].replace("BRG-", "#"), fill=NAVY_TEXT if is_hi else GRAY_MUTED, font=("Segoe UI", 9, "bold" if is_hi else "normal"))
            if is_hi and callout is None:
                callout = (cx, y1, item)

        if callout:
            cx, y1, item = callout
            bw, bh = 126, 36
            bx1 = max(pad_l, min(w - pad_r - bw, cx - bw / 2))
            by1 = max(4, y1 - bh - 6)
            c.create_rectangle(bx1, by1, bx1 + bw, by1 + bh, fill=BG_WHITE, outline=BORDER_LIGHT, width=1)
            c.create_text(bx1 + bw / 2, by1 + 12, text=f"{item['stok']} Unit Tersedia", fill=TEAL_PRIMARY, font=("Segoe UI", 9, "bold"))
            c.create_text(bx1 + bw / 2, by1 + 25, text=item["nama"][:18], fill=GRAY_MUTED, font=("Segoe UI", 8))

    def pilih_halaman(self, nama):
        self.page_inv.grid_forget()
        self.page_qc.grid_forget()
        self.page_stack.grid_forget()
        for key, (btn, conn) in self.nav_items.items():
            if key == nama:
                btn.configure(fg_color=BG_WHITE, text_color=NAVY_TEXT, hover_color=BG_WHITE)
                conn.configure(fg_color=BG_WHITE)
            else:
                btn.configure(fg_color="transparent", text_color=BG_WHITE, hover_color=TEAL_DARK)
                conn.configure(fg_color="transparent")
        if nama == "inventaris":
            self.page_inv.grid(row=1, column=0, sticky="nsew")
            self.gambar_grafik_stok()
        elif nama == "queue":
            self.page_qc.grid(row=1, column=0, sticky="nsew")
        else:
            self.page_stack.grid(row=1, column=0, sticky="nsew")

    def format_rupiah(self, angka):
        return f"Rp {int(angka):,}".replace(",", ".")

    def refresh_semua_tampilan(self, data_kustom=None):
        semua, antrean, riwayat = bg.ambil_semua_barang(), bg.lihat_antrean_qc(), bg.lihat_riwayat_terbaru()
        stok_rendah = [b for b in semua if b["stok"] < 10]
        self.lbl_side_title.configure(text=f"{len(semua)} Jenis Barang")
        self.lbl_side_sub.configure(text=f"Total {sum(b['stok'] for b in semua)} unit stok aktif\n{len(riwayat)} aktivitas tercatat.")
        self.lbl_deco_info.configure(text=f"Antrean QC: {len(antrean)} Paket")
        self.lbl_alert_title.configure(text="Stok Menipis!" if stok_rendah else "Stok Aman!")
        self.lbl_alert_desc.configure(text=f"Ada {len(stok_rendah)} barang dengan\nstok di bawah 10 unit.\nKlik untuk urutkan." if stok_rendah else "Seluruh barang memiliki\nstok >= 10 unit.\nGudang terkendali.")

        for row in self.tree_inv.get_children():
            self.tree_inv.delete(row)
        sumber = semua if data_kustom is None else data_kustom
        for b in sumber:
            self.tree_inv.insert("", tk.END, values=(b["kode"], b["nama"], b["kategori"], "Menipis" if b["stok"] < 10 else "Tersedia", self.format_rupiah(b["harga"]), f"{b['stok']} unit"))
        self.gambar_grafik_stok(sumber)

        for row in self.tree_qc.get_children():
            self.tree_qc.delete(row)
        for idx, p in enumerate(antrean, start=1):
            self.tree_qc.insert("", tk.END, values=("Antrean #1 (Depan)" if idx == 1 else f"Antrean #{idx}", p["waktu_tiba"], p["kode"], p["nama"], p["jumlah"], self.format_rupiah(p["harga"])))

        for row in self.tree_stack.get_children():
            self.tree_stack.delete(row)
        for idx, log in enumerate(riwayat):
            d = log["data"]
            self.tree_stack.insert("", tk.END, values=("TOP (Terbaru)" if idx == 0 else f"Level -{idx}", log["waktu"], log["aksi"], d["kode"], d["nama"], log["jumlah"]))

    def saat_baris_dipilih(self, event):
        sel = self.tree_inv.selection()
        if sel:
            self.kode_terpilih = self.tree_inv.item(sel[0], "values")[0]
            self.gambar_grafik_stok()

    def aksi_cari(self):
        kw = self.entry_search.get().strip()
        if not kw:
            messagebox.showwarning("Peringatan", "Masukkan kata kunci atau kode barang terlebih dahulu.")
            return
        if self.opt_search_mode.get() == "Linear Search":
            hasil = bg.linear_search_barang(kw)
            self.refresh_semua_tampilan(hasil)
            if not hasil:
                messagebox.showinfo("Hasil Pencarian", f"Tidak ditemukan barang untuk '{kw}'.")
        else:
            hasil = bg.binary_search_kode(kw)
            if hasil:
                self.kode_terpilih = hasil["kode"]
                self.refresh_semua_tampilan([hasil])
            else:
                self.refresh_semua_tampilan([])
                messagebox.showinfo("Hasil Pencarian", f"Kode '{kw.upper()}' tidak ditemukan.")

    def aksi_reset(self):
        self.entry_search.delete(0, tk.END)
        self.kode_terpilih = None
        self.refresh_semua_tampilan()

    def aksi_urutkan(self):
        key, asc, algo = self.opt_sort_key.get(), self.opt_sort_dir.get() == "Ascending", self.opt_sort_algo.get()
        self.refresh_semua_tampilan(bg.bubble_sort_barang(key, asc) if algo == "Bubble Sort" else bg.selection_sort_barang(key, asc))

    def aksi_sorot_stok_menipis(self):
        self.opt_sort_key.set("stok")
        self.opt_sort_dir.set("Ascending")
        self.opt_sort_algo.set("Bubble Sort")
        self.kode_terpilih = None
        self.refresh_semua_tampilan(bg.bubble_sort_barang("stok", ascending=True))

    def aksi_ubah_stok(self, tipe):
        if not self.kode_terpilih:
            messagebox.showwarning("Pilih Barang", "Klik salah satu baris barang pada tabel terlebih dahulu.")
            return
        try:
            jml = int(self.entry_qty_aksi.get().strip())
            sukses, pesan = bg.update_stok(self.kode_terpilih, jml, tipe=tipe)
            if sukses:
                self.entry_qty_aksi.delete(0, tk.END)
                self.refresh_semua_tampilan()
                messagebox.showinfo("Berhasil", pesan)
            else:
                messagebox.showerror("Gagal", pesan)
        except ValueError:
            messagebox.showerror("Input Salah", "Masukkan jumlah unit dalam bentuk angka.")

    def aksi_hapus_barang(self):
        if not self.kode_terpilih:
            messagebox.showwarning("Pilih Barang", "Klik salah satu baris barang pada tabel terlebih dahulu.")
            return
        if messagebox.askyesno("Konfirmasi", f"Hapus barang '{self.kode_terpilih}' dari gudang?"):
            sukses, pesan = bg.hapus_barang(self.kode_terpilih)
            if sukses:
                self.kode_terpilih = None
                self.refresh_semua_tampilan()
                messagebox.showinfo("Terhapus", pesan)
            else:
                messagebox.showerror("Gagal", pesan)

    def aksi_enqueue_qc(self):
        try:
            kode, nama, kat = self.qc_kode.get().strip(), self.qc_nama.get().strip(), self.qc_kategori.get().strip()
            jml, harga = int(self.qc_jumlah.get().strip()), int(self.qc_harga.get().strip())
            if not kode or not nama or not kat:
                messagebox.showwarning("Peringatan", "Lengkapi seluruh data paket kiriman.")
                return
            sukses, pesan = bg.tambah_antrean_qc(kode, nama, kat, jml, harga)
            if sukses:
                for e in (self.qc_kode, self.qc_nama, self.qc_kategori, self.qc_jumlah, self.qc_harga):
                    e.delete(0, tk.END)
                self.refresh_semua_tampilan()
                messagebox.showinfo("Masuk Antrean", pesan)
            else:
                messagebox.showerror("Gagal", pesan)
        except ValueError:
            messagebox.showerror("Input Salah", "Jumlah dan Harga harus berupa angka.")

    def aksi_dequeue_qc(self, lolos):
        sukses, pesan = bg.proses_antrean_qc(lolos_qc=lolos)
        if sukses:
            self.refresh_semua_tampilan()
            messagebox.showinfo("Hasil Pemeriksaan QC", pesan)
        else:
            messagebox.showwarning("Antrean Kosong", pesan)

    def aksi_undo(self):
        sukses, pesan = bg.undo_transaksi_terakhir()
        if sukses:
            self.refresh_semua_tampilan()
            messagebox.showinfo("Undo Berhasil", pesan)
        else:
            messagebox.showwarning("Info", pesan)


if __name__ == "__main__":
    app = AplikasiGudangPinHome()
    app.mainloop()