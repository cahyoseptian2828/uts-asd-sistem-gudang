from collections import deque
from datetime import datetime

daftar_barang = [
    {"kode": "B001", "nama": "Uniqlo U Airism Cotton Oversized T-Shirt", "kategori": "Kaos", "stok": 145, "harga": 199000},
    {"kode": "B002", "nama": "Uniqlo Flannel Checked Long Sleeve Shirt", "kategori": "Kemeja", "stok": 82, "harga": 399000},
    {"kode": "B003", "nama": "Uniqlo Dry-EX Crew Neck T-Shirt", "kategori": "Kaos", "stok": 120, "harga": 249000},
    {"kode": "B004", "nama": "H&M Relaxed Fit Hoodie Cotton", "kategori": "Hoodie", "stok": 68, "harga": 449000},
    {"kode": "B005", "nama": "H&M Regular Fit Oxford Shirt", "kategori": "Kemeja", "stok": 94, "harga": 349000},
    {"kode": "B006", "nama": "Zara Heavyweight Boxy Fit T-Shirt", "kategori": "Kaos", "stok": 75, "harga": 329000},
    {"kode": "B007", "nama": "Zara Textured Knit Polo Shirt", "kategori": "Polo", "stok": 58, "harga": 599000},
    {"kode": "B008", "nama": "Pull&Bear Graphic Print Oversized Tee", "kategori": "Kaos", "stok": 110, "harga": 279000},
    {"kode": "B009", "nama": "Bershka Boxy Denim Trucker Jacket", "kategori": "Jaket", "stok": 52, "harga": 799000},
    {"kode": "B010", "nama": "Zara Faux Leather Varsity Bomber Jacket", "kategori": "Jaket", "stok": 54, "harga": 999000},

    {"kode": "B011", "nama": "Nike Sportswear Club Fleece Hoodie", "kategori": "Hoodie", "stok": 88, "harga": 849000},
    {"kode": "B012", "nama": "Nike Dri-FIT Legend Training T-Shirt", "kategori": "Kaos", "stok": 135, "harga": 379000},
    {"kode": "B013", "nama": "Nike Windrunner Woven Hooded Jacket", "kategori": "Jaket", "stok": 61, "harga": 1299000},
    {"kode": "B014", "nama": "Adidas Originals Adicolor Classics 3-Stripes Tee", "kategori": "Kaos", "stok": 118, "harga": 450000},
    {"kode": "B015", "nama": "Adidas Beckenbauer Track Top Jacket", "kategori": "Jaket", "stok": 64, "harga": 1200000},
    {"kode": "B016", "nama": "Adidas Tiro 24 Training Jersey", "kategori": "Jersey", "stok": 97, "harga": 550000},
    {"kode": "B017", "nama": "Puma Essentials Logo Crewneck Sweatshirt", "kategori": "Sweater", "stok": 79, "harga": 699000},
    {"kode": "B018", "nama": "New Balance Athletics French Terry Hoodie", "kategori": "Hoodie", "stok": 66, "harga": 899000},
    {"kode": "B019", "nama": "Champion Reverse Weave Script Crewneck", "kategori": "Sweater", "stok": 73, "harga": 950000},
    {"kode": "B020", "nama": "Under Armour Tech 2.0 Short Sleeve Tee", "kategori": "Kaos", "stok": 104, "harga": 429000},

    {"kode": "B021", "nama": "Stussy Basic Logo Pigment Dyed Tee", "kategori": "Kaos", "stok": 72, "harga": 950000},
    {"kode": "B022", "nama": "Stussy 8 Ball Fleece Zip Hoodie", "kategori": "Hoodie", "stok": 53, "harga": 2450000},
    {"kode": "B023", "nama": "Carhartt WIP Pocket Loose T-Shirt", "kategori": "Kaos", "stok": 86, "harga": 790000},
    {"kode": "B024", "nama": "Carhartt WIP Detroit Canvas Work Jacket", "kategori": "Jaket", "stok": 51, "harga": 3200000},
    {"kode": "B025", "nama": "Dickies 1574 Short Sleeve Work Shirt", "kategori": "Kemeja", "stok": 92, "harga": 649000},
    {"kode": "B026", "nama": "Dickies Eisenhower Unlined Work Jacket", "kategori": "Jaket", "stok": 59, "harga": 1350000},
    {"kode": "B027", "nama": "Supreme Box Logo Cotton Crewneck", "kategori": "Sweater", "stok": 50, "harga": 4500000},
    {"kode": "B028", "nama": "Bape College Ape Head Graphic Tee", "kategori": "Kaos", "stok": 57, "harga": 1650000},
    {"kode": "B029", "nama": "Bape Shark Full Zip Camo Hoodie", "kategori": "Hoodie", "stok": 50, "harga": 5200000},
    {"kode": "B030", "nama": "Palace Tri-Ferg Classic Heavy Tee", "kategori": "Kaos", "stok": 63, "harga": 1150000},

    {"kode": "B031", "nama": "Fear of God Essentials Core Collection Tee", "kategori": "Kaos", "stok": 95, "harga": 1350000},
    {"kode": "B032", "nama": "Fear of God Essentials Pullover Hoodie", "kategori": "Hoodie", "stok": 77, "harga": 2250000},
    {"kode": "B033", "nama": "Comme des Garcons Play Heart Logo Tee", "kategori": "Kaos", "stok": 69, "harga": 1750000},
    {"kode": "B034", "nama": "Comme des Garcons Play Wool Cardigan", "kategori": "Cardigan", "stok": 52, "harga": 3850000},
    {"kode": "B035", "nama": "Stone Island Compass Patch Garment Dyed Sweatshirt", "kategori": "Sweater", "stok": 54, "harga": 4200000},
    {"kode": "B036", "nama": "Stone Island Crinkle Reps NY Down Jacket", "kategori": "Jaket", "stok": 50, "harga": 8900000},
    {"kode": "B037", "nama": "Off-White Caravaggio Arrows Over Tee", "kategori": "Kaos", "stok": 55, "harga": 3950000},
    {"kode": "B038", "nama": "Palm Angels Classic Logo Over Tee", "kategori": "Kaos", "stok": 60, "harga": 3600000},
    {"kode": "B039", "nama": "Ami Paris Ami de Coeur Organic Cotton Tee", "kategori": "Kaos", "stok": 71, "harga": 2100000},
    {"kode": "B040", "nama": "Maison Kitsune Fox Head Patch Polo", "kategori": "Polo", "stok": 65, "harga": 2350000},

    {"kode": "B041", "nama": "Polo Ralph Lauren Custom Slim Fit Mesh Polo", "kategori": "Polo", "stok": 84, "harga": 1690000},
    {"kode": "B042", "nama": "Polo Ralph Lauren Classic Oxford Button-Down Shirt", "kategori": "Kemeja", "stok": 76, "harga": 1890000},
    {"kode": "B043", "nama": "Lacoste L.12.12 Classic Petit Pique Polo", "kategori": "Polo", "stok": 89, "harga": 1590000},
    {"kode": "B044", "nama": "Fred Perry Twin Tipped M3600 Polo Shirt", "kategori": "Polo", "stok": 74, "harga": 1450000},
    {"kode": "B045", "nama": "Tommy Hilfiger Essential Flag Crewneck Tee", "kategori": "Kaos", "stok": 102, "harga": 699000},
    {"kode": "B046", "nama": "Tommy Hilfiger Collegiate Zip Thru Hoodie", "kategori": "Hoodie", "stok": 62, "harga": 1550000},
    {"kode": "B047", "nama": "Levi's Classic Housemark Tab T-Shirt", "kategori": "Kaos", "stok": 128, "harga": 349000},
    {"kode": "B048", "nama": "Levi's Barstow Western Denim Shirt", "kategori": "Kemeja", "stok": 81, "harga": 899000},
    {"kode": "B049", "nama": "Levi's Type III Sherpa Trucker Jacket", "kategori": "Jaket", "stok": 56, "harga": 1599000},
    {"kode": "B050", "nama": "Calvin Klein Monogram Logo Cotton Tee", "kategori": "Kaos", "stok": 96, "harga": 649000},

    {"kode": "B051", "nama": "The North Face 1996 Retro Nuptse Jacket", "kategori": "Jaket", "stok": 53, "harga": 4650000},
    {"kode": "B052", "nama": "The North Face Half Dome Cotton Tee", "kategori": "Kaos", "stok": 114, "harga": 549000},
    {"kode": "B053", "nama": "The North Face Venture 2 Waterproof Jacket", "kategori": "Jaket", "stok": 67, "harga": 1850000},
    {"kode": "B054", "nama": "Patagonia P-6 Logo Responsibili-Tee", "kategori": "Kaos", "stok": 91, "harga": 750000},
    {"kode": "B055", "nama": "Patagonia Better Sweater Quarter-Zip Fleece", "kategori": "Sweater", "stok": 58, "harga": 2150000},
    {"kode": "B056", "nama": "Arc'teryx Beta LT Gore-Tex Shell Jacket", "kategori": "Jaket", "stok": 50, "harga": 6800000},
    {"kode": "B057", "nama": "Columbia Silver Ridge Utility Lite Long Sleeve", "kategori": "Kemeja", "stok": 78, "harga": 999000},
    {"kode": "B058", "nama": "Eiger Mountaineering Equator Windproof Jacket", "kategori": "Jaket", "stok": 95, "harga": 689000},
    {"kode": "B059", "nama": "Eiger 1989 Tropic Bugis Tactical Shirt", "kategori": "Kemeja", "stok": 112, "harga": 389000},
    {"kode": "B060", "nama": "Consina Alpine Breathable Outdoor Tee", "kategori": "Kaos", "stok": 130, "harga": 185000},

    {"kode": "B061", "nama": "Erigo Oversized T-Shirt Tokyo Series", "kategori": "Kaos", "stok": 210, "harga": 119000},
    {"kode": "B062", "nama": "Erigo Coach Jacket Kanagawa Wave", "kategori": "Jaket", "stok": 142, "harga": 229000},
    {"kode": "B063", "nama": "Erigo Flannel Shirt Tartan Mustard", "kategori": "Kemeja", "stok": 116, "harga": 189000},
    {"kode": "B064", "nama": "Roughneck 1991 Sig Black Pullover Hoodie", "kategori": "Hoodie", "stok": 154, "harga": 245000},
    {"kode": "B065", "nama": "Roughneck 1991 Varsity Jacket College Edition", "kategori": "Jaket", "stok": 87, "harga": 349000},
    {"kode": "B066", "nama": "Thanksinsomnia Boxy Graphic Tee Cyber", "kategori": "Kaos", "stok": 124, "harga": 195000},
    {"kode": "B067", "nama": "Thanksinsomnia Heavy Fleece Zip Hoodie", "kategori": "Hoodie", "stok": 79, "harga": 395000},
    {"kode": "B068", "nama": "Screamous Crown Line Heavyweight T-Shirt", "kategori": "Kaos", "stok": 138, "harga": 165000},
    {"kode": "B069", "nama": "Maternal Disaster Doom Metal Graphic Tee", "kategori": "Kaos", "stok": 98, "harga": 215000},
    {"kode": "B070", "nama": "Maternal Disaster Workshirt Twill Black", "kategori": "Kemeja", "stok": 72, "harga": 365000},

    {"kode": "B071", "nama": "Public Culture Mental Health Club Oversized Tee", "kategori": "Kaos", "stok": 85, "harga": 289000},
    {"kode": "B072", "nama": "Public Culture Contrast Stitch Crewneck", "kategori": "Sweater", "stok": 63, "harga": 479000},
    {"kode": "B073", "nama": "Dominate Jakarta Tactical Utility Vest", "kategori": "Outerwear", "stok": 57, "harga": 549000},
    {"kode": "B074", "nama": "Shining Bright Typography Boxy Hoodie", "kategori": "Hoodie", "stok": 108, "harga": 299000},
    {"kode": "B075", "nama": "Bloods Industries Classic Script Raglan Tee", "kategori": "Kaos", "stok": 146, "harga": 155000},
    {"kode": "B076", "nama": "Wellborn Company Corduroy Overshirt", "kategori": "Kemeja", "stok": 83, "harga": 329000},
    {"kode": "B077", "nama": "Cosmonauts Space Exploration Graphic Tee", "kategori": "Kaos", "stok": 115, "harga": 225000},
    {"kode": "B078", "nama": "Dreambirds Artwear Mythical Owl Tee", "kategori": "Kaos", "stok": 93, "harga": 235000},
    {"kode": "B079", "nama": "Kamengski Parody Retro Jersey", "kategori": "Jersey", "stok": 74, "harga": 275000},
    {"kode": "B080", "nama": "Leafgang Worldwide Puff Print Hoodie", "kategori": "Hoodie", "stok": 68, "harga": 385000},

    {"kode": "B081", "nama": "Tenue de Attire Parisian Cuban Collar Shirt", "kategori": "Kemeja", "stok": 105, "harga": 299000},
    {"kode": "B082", "nama": "Tenue de Attire Knit Cardigan Breton Stripe", "kategori": "Cardigan", "stok": 71, "harga": 379000},
    {"kode": "B083", "nama": "The Executive Slim Fit Formal White Shirt", "kategori": "Kemeja", "stok": 132, "harga": 349000},
    {"kode": "B084", "nama": "The Executive Smart Casual Blazer Navy", "kategori": "Outerwear", "stok": 55, "harga": 699000},
    {"kode": "B085", "nama": "3Second Daily Comfort Regular Tee", "kategori": "Kaos", "stok": 185, "harga": 149000},
    {"kode": "B086", "nama": "Greenlight Ariel Series Cotton Polo", "kategori": "Polo", "stok": 122, "harga": 219000},
    {"kode": "B087", "nama": "Cottonink Linen Blend Relaxed Tunic Shirt", "kategori": "Kemeja", "stok": 90, "harga": 289000},
    {"kode": "B088", "nama": "Brodo Essential Supima Cotton Tee", "kategori": "Kaos", "stok": 140, "harga": 179000},
    {"kode": "B089", "nama": "Hammer Classic Striped Pique Polo", "kategori": "Polo", "stok": 99, "harga": 249000},
    {"kode": "B090", "nama": "Geela Basic Ribbed Knit Top", "kategori": "Sweater", "stok": 117, "harga": 199000},

    {"kode": "B091", "nama": "Vans Off The Wall Classic Checkerboard Tee", "kategori": "Kaos", "stok": 134, "harga": 399000},
    {"kode": "B092", "nama": "Vans Torrey Coaches Windbreaker Jacket", "kategori": "Jaket", "stok": 64, "harga": 949000},
    {"kode": "B093", "nama": "Converse Star Chevron Embroidered Tee", "kategori": "Kaos", "stok": 126, "harga": 359000},
    {"kode": "B094", "nama": "Converse Go-To All Star Pullover Hoodie", "kategori": "Hoodie", "stok": 82, "harga": 799000},
    {"kode": "B095", "nama": "Muji Organic Cotton Washed Broadcloth Shirt", "kategori": "Kemeja", "stok": 96, "harga": 449000},
    {"kode": "B096", "nama": "Muji French Linen Stand Collar Shirt", "kategori": "Kemeja", "stok": 78, "harga": 599000},
    {"kode": "B097", "nama": "Gap Arch Logo Fleece Pullover Hoodie", "kategori": "Hoodie", "stok": 88, "harga": 749000},
    {"kode": "B098", "nama": "Gap Classic Pocket Jersey T-Shirt", "kategori": "Kaos", "stok": 150, "harga": 299000},
    {"kode": "B099", "nama": "COS Clean Cut Regular Heavyweight T-Shirt", "kategori": "Kaos", "stok": 84, "harga": 690000},
    {"kode": "B100", "nama": "COS Relaxed Merino Wool Knit Sweater", "kategori": "Sweater", "stok": 57, "harga": 1490000},
]
antrean_qc = deque()
riwayat_stack = []

def catat_riwayat(aksi, data_barang, jumlah=0):
    """Mendorong (PUSH) log transaksi ke puncak Stack."""
    log = {
        "waktu": datetime.now().strftime("%H:%M:%S"),
        "aksi": aksi,  # 'TAMBAH', 'STOK_MASUK', 'STOK_KELUAR', 'HAPUS'
        "data": data_barang.copy(),
        "jumlah": jumlah
    }
    riwayat_stack.append(log)
def lihat_riwayat_terbaru():
    """Menampilkan isi Stack dari yang paling baru masuk (atas ke bawah)."""
    return list(reversed(riwayat_stack))
def undo_transaksi_terakhir():
    """Mengambil (POP) transaksi terakhir dari Stack dan membatalkannya."""
    if not riwayat_stack:
        return False, "Tidak ada transaksi yang bisa dibatalkan (Stack kosong)."
    transaksi = riwayat_stack.pop()
    aksi = transaksi["aksi"]
    data = transaksi["data"]
    jumlah = transaksi["jumlah"]
    if aksi == "TAMBAH":
        # Hapus kembali barang yang baru saja ditambahkan
        for i in range(len(daftar_barang)):
            if daftar_barang[i]["kode"] == data["kode"]:
                daftar_barang.pop(i)
                break
        return True, f"UNDO berhasil: Penambahan '{data['nama']}' dibatalkan."
    elif aksi == "STOK_MASUK":
        # Kurangi kembali stok yang sempat bertambah
        for item in daftar_barang:
            if item["kode"] == data["kode"]:
                item["stok"] -= jumlah
                break
        return True, f"UNDO berhasil: Penambahan {jumlah} stok '{data['nama']}' dibatalkan."
    elif aksi == "STOK_KELUAR":
        # Kembalikan stok yang sempat berkurang
        for item in daftar_barang:
            if item["kode"] == data["kode"]:
                item["stok"] += jumlah
                break
        return True, f"UNDO berhasil: Pengeluaran {jumlah} stok '{data['nama']}' dibatalkan."
    elif aksi == "HAPUS":
        # Masukkan kembali barang yang sempat terhapus
        daftar_barang.append(data)
        return True, f"UNDO berhasil: Barang '{data['nama']}' dipulihkan ke gudang."
    return False, "Jenis transaksi tidak dikenali."
def ambil_semua_barang():
    """Mengembalikan seluruh data barang di gudang."""
    return daftar_barang
def cari_indeks_kode(kode):
    """Fungsi bantu untuk mencari posisi indeks barang berdasarkan kode."""
    for i in range(len(daftar_barang)):
        if daftar_barang[i]["kode"].lower() == kode.lower():
            return i
    return -1

def tambah_barang(kode, nama, kategori, stok, harga):
    """Menambahkan barang baru ke gudang dengan validasi kode unik."""
    if cari_indeks_kode(kode) != -1:
        return False, f"Gagal: Kode barang '{kode}' sudah terdaftar."

    if stok < 0 or harga < 0:
        return False, "Gagal: Stok dan harga tidak boleh bernilai negatif."
    barang_baru = {
        "kode": kode.upper(),
        "nama": nama,
        "kategori": kategori,
        "stok": int(stok),
        "harga": int(harga)
    }
    daftar_barang.append(barang_baru)
    catat_riwayat("TAMBAH", barang_baru, stok)
    return True, f"Barang '{nama}' ({barang_baru['kode']}) berhasil ditambahkan."

def update_stok(kode, jumlah, tipe="masuk"):
    """Mengubah stok barang ('masuk' untuk tambah, 'keluar' untuk ambil)."""
    if jumlah <= 0:
        return False, "Gagal: Jumlah barang harus lebih dari 0."

    idx = cari_indeks_kode(kode)
    if idx == -1:
        return False, f"Gagal: Kode barang '{kode}' tidak ditemukan."

    barang = daftar_barang[idx]

    if tipe == "masuk":
        barang["stok"] += jumlah
        catat_riwayat("STOK_MASUK", barang, jumlah)
        return True, f"Stok '{barang['nama']}' bertambah +{jumlah}. Total: {barang['stok']}."
    elif tipe == "keluar":
        if barang["stok"] < jumlah:
            return False, f"Gagal: Stok '{barang['nama']}' tidak cukup (Sisa: {barang['stok']})."
        barang["stok"] -= jumlah
        catat_riwayat("STOK_KELUAR", barang, jumlah)
        return True, f"Stok '{barang['nama']}' berkurang -{jumlah}. Sisa: {barang['stok']}."

    return False, "Tipe transaksi harus 'masuk' atau 'keluar'."
def hapus_barang(kode):
    """Menghapus barang dari gudang berdasarkan kode."""
    idx = cari_indeks_kode(kode)
    if idx == -1:
        return False, f"Gagal: Kode barang '{kode}' tidak ditemukan."

    barang_terhapus = daftar_barang.pop(idx)
    catat_riwayat("HAPUS", barang_terhapus)
    return True, f"Barang '{barang_terhapus['nama']}' berhasil dihapus dari gudang."


def tambah_antrean_qc(kode, nama, kategori, jumlah, harga):
    """ENQUEUE: Memasukkan barang kiriman supplier ke belakang antrean QC."""
    if jumlah <= 0:
        return False, "Gagal: Jumlah kiriman harus lebih dari 0."

    paket = {
        "kode": kode.upper(),
        "nama": nama,
        "kategori": kategori,
        "jumlah": int(jumlah),
        "harga": int(harga),
        "waktu_tiba": datetime.now().strftime("%H:%M:%S")
    }
    antrean_qc.append(paket)
    return True, f"Paket '{nama}' ({jumlah} unit) masuk ke antrean QC."
def proses_antrean_qc(lolos_qc=True):
    """DEQUEUE: Memproses barang paling depan (pertama datang) di antrean QC."""
    if not antrean_qc:
        return False, "Antrean QC kosong, tidak ada barang yang menunggu diperiksa."


    paket = antrean_qc.popleft()

    if not lolos_qc:
        return True, f"QC Ditolak: Paket '{paket['nama']}' dikembalikan ke supplier."

    idx = cari_indeks_kode(paket["kode"])
    if idx != -1:
        daftar_barang[idx]["stok"] += paket["jumlah"]
        catat_riwayat("STOK_MASUK", daftar_barang[idx], paket["jumlah"])
        return True, f"QC Lolos: Stok '{paket['nama']}' ditambahkan +{paket['jumlah']} ke rak utama."
    else:
        barang_baru = {
            "kode": paket["kode"],
            "nama": paket["nama"],
            "kategori": paket["kategori"],
            "stok": paket["jumlah"],
            "harga": paket["harga"]
        }
        daftar_barang.append(barang_baru)
        catat_riwayat("TAMBAH", barang_baru, paket["jumlah"])
        return True, f"QC Lolos: Barang baru '{paket['nama']}' resmi masuk ke inventaris."


def lihat_antrean_qc():
    """Melihat daftar barang yang sedang mengantre di QC."""
    return list(antrean_qc)


def bubble_sort_barang(kriteria="stok", ascending=True):
    """
    Mengurutkan daftar barang menggunakan algoritma BUBBLE SORT manual.
    Kriteria valid: 'stok', 'harga', 'nama', 'kode'
    """

    hasil = [item.copy() for item in daftar_barang]
    n = len(hasil)

    for i in range(n - 1):
        ada_pertukaran = False
        for j in range(0, n - i - 1):
            nilai_kiri = hasil[j][kriteria]
            nilai_kanan = hasil[j + 1][kriteria]

            if isinstance(nilai_kiri, str):
                nilai_kiri = nilai_kiri.lower()
                nilai_kanan = nilai_kanan.lower()

            kondisi_tukar = (nilai_kiri > nilai_kanan) if ascending else (nilai_kiri < nilai_kanan)

            if kondisi_tukar:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                ada_pertukaran = True

        if not ada_pertukaran:
            break

    return hasil


def selection_sort_barang(kriteria="harga", ascending=True):
    """
    Mengurutkan daftar barang menggunakan algoritma SELECTION SORT manual.
    """
    hasil = [item.copy() for item in daftar_barang]
    n = len(hasil)

    for i in range(n):
        indeks_target = i
        for j in range(i + 1, n):
            nilai_saat_ini = hasil[j][kriteria]
            nilai_target = hasil[indeks_target][kriteria]

            if isinstance(nilai_saat_ini, str):
                nilai_saat_ini = nilai_saat_ini.lower()
                nilai_target = nilai_target.lower()

            if ascending:
                if nilai_saat_ini < nilai_target:
                    indeks_target = j
            else:
                if nilai_saat_ini > nilai_target:
                    indeks_target = j

        hasil[i], hasil[indeks_target] = hasil[indeks_target], hasil[i]

    return hasil

def linear_search_barang(kata_kunci):
    """
    Pencarian beruntun (LINEAR SEARCH) berdasarkan kode, nama, atau kategori.
    Cocok untuk pencarian kata kunci sebagian (parsial).
    """
    hasil_temuan = []
    keyword = kata_kunci.lower().strip()

    for barang in daftar_barang:
        if (keyword in barang["kode"].lower() or
                keyword in barang["nama"].lower() or
                keyword in barang["kategori"].lower()):
            hasil_temuan.append(barang)

    return hasil_temuan

def binary_search_kode(target_kode):
    """
    Pencarian bagi dua (BINARY SEARCH) khusus untuk mencari Kode Barang secara tepat.
    Syarat mutlak Binary Search: data harus diurutkan terlebih dahulu.
    """
    data_terurut = bubble_sort_barang(kriteria="kode", ascending=True)
    target = target_kode.upper().strip()

    low = 0
    high = len(data_terurut) - 1

    while low <= high:
        mid = (low + high) // 2
        kode_tengah = data_terurut[mid]["kode"]

        if kode_tengah == target:
            return data_terurut[mid]
        elif kode_tengah < target:
            low = mid + 1
        else:
            high = mid - 1

    return None

