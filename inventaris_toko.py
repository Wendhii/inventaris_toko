menu = ["Tambah Barang", "Tampilkan Barang", "Update Barang", "Hapus Barang", "Sorting Barang", "Cari Barang", "Laporan"]

daftar_barang = [
    {
        "kode_barang": "1",
        "nama_barang": "Indomie",
        "kategori": "makanan",
        "stok": 50,
        "harga_satuan": 4000,
        "status": "Aman"
    },
    {
        "kode_barang": "2",
        "nama_barang": "mizone",
        "kategori": "minuman",
        "stok": 30,
        "harga_satuan": 5000,
        "status": "Aman"
    },
    {
        "kode_barang": "3",
        "nama_barang": "susu",
        "kategori": "minuman",
        "stok": 50,
        "harga_satuan": 4000,
        "status": "Aman"
    },
    {
        "kode_barang": "4",
        "nama_barang": "beras",
        "kategori": "makanan",
        "stok": 50,
        "harga_satuan": 12000,
        "status": "Aman"
    },
    {
        "kode_barang": "5",
        "nama_barang": "Sabun",
        "kategori": "alat mandi",
        "stok": 2,
        "harga_satuan": 12000,
        "status": "Aman"
    },
    {
        "kode_barang": "6",
        "nama_barang": "Sampo",
        "kategori": "alat mandi",
        "stok": 4,
        "harga_satuan": 12000,
        "status": "Aman"
    },
]
     
# fungsi menambahkan barang baru
def barang_baru(kode_barang, nama_barang, kategori, stok, harga_satuan, status):
    daftar_barang.append(
        {
            "kode_barang": kode_barang,
            "nama_barang": nama_barang,
            "kategori": kategori,
            "stok": stok,
            "harga_satuan": harga_satuan,
            "status" : status
        }
    )

# menampilkan daftar barang
def barang(barang):
    for i in barang:
        print(f"""
Kode Barang : {i['kode_barang']}
Nama Barang : {i['nama_barang']}
Kategori    : {i['kategori']}
Stok        : {i['stok']}
Harga Satuan: {i['harga_satuan']}
Status      : {i['status']}
""")
barang(daftar_barang)

# fungsi update barang
def update_barang(nama_target):
    for barang in daftar_barang:
        if barang['nama_barang'].lower() == nama_target.lower():
            barang['kode_barang'] = input("Kode baru: ")
            barang['nama_barang'] = input("Nama baru: ")
            barang['stok'] = int(input("Stok baru: "))
            barang['harga_satuan'] = int(input("Harga baru: "))
            print("Data berhasil diupdate!")
            return
    print("Barang tidak ditemukan!")

# fungsi hapus barang
def hapus_barang(status):
    for hapus_barang in daftar_barang:
        if status.lower() == hapus_barang['nama_barang'].lower():
            hapus_barang['stok'] = 0
            hapus_barang['status'] = "Tidak aktif"
            print(f"{status} berhasil di hapus")
            return
    print("Barang yang akan di hapus tidak ditemukan!")
        
# fungsi sorting berdasrkan kategori
def sorting (kunci_sorting):
    ketemu = False
    for cari_kategori in daftar_barang:
        if kunci_sorting.lower() == cari_kategori['kategori'].lower():
            ketemu = True
            print(f"{cari_kategori['nama_barang']}")
    if not ketemu:
        print("rawr")

# fungsi cari barang
def cari(kata_kunci):
    ketemu = False
    for cari_barang in daftar_barang:
        if kata_kunci.lower() in cari_barang['nama_barang'].lower():
            ketemu = True
            print(f"{cari_barang['nama_barang']}")
    if not ketemu:
        print("Barang tidak ditemukan!")

# fitur
print("===== FITUR =====")
for daftar_menu in range(len(menu)):
    print(f"{daftar_menu + 1}. {menu[daftar_menu]}")
    
# logika program
program_start = True
while program_start:
    fitur = input("Pilih Fitur (ketik: 0 untuk keluar): ")
    if fitur == "1":
        kode = input("Kode Barang: ")
        
        # cek duplikasi kode barang
        duplikasi = False
        for duplikat in daftar_barang:
            if kode == duplikat['kode_barang']:
                nama_barang = duplikat['nama_barang']
                duplikasi = True
                break 
        if duplikasi:
            print(f"Kode barang {kode} sudah digunakan untuk {nama_barang}!")
        else:
            nama = input("Nama Barang: ")
            kategori_barang = input("Kategori: ")
            stok_barang = int(input("Stok: "))
            harga = int(input("Harga: "))
            if stok_barang > 0:
                status = "Tersedia"
            else:
                status = "Tidak Tersedia"
            barang_baru(kode, nama, kategori_barang, stok_barang, harga, status)
    elif fitur == "2":
        print("===== Daftar Barang =====")
        barang(daftar_barang)
    elif fitur == "3":
        update = input("Mau Ubah apa? (kode/nama): ")
        update_barang(update)
    elif fitur == "4":
        hapus = input("Mau hapus apa? (masukan nama barang): ")
        hapus_barang(hapus) 
    elif fitur == "5":
        sorting_barang = input("Pilih kategori (makanan/minuman): ") 
        sorting(sorting_barang)
    elif fitur == "6":
        cari_barang = input("Mau cari barang apa?: ")
        cari(cari_barang)
    elif fitur == "7":
        total_barang = 0
        total_harga = 0
        cari_stok = False
        stok_minus = [] 
        for laporan in daftar_barang:
            total_barang += laporan['stok'] 
            total_harga += laporan['stok'] * laporan['harga_satuan']
            if laporan['stok'] < 5:
                stok_minus.append(laporan["nama_barang"])  
        print(f"""
==== LAPORAN INVENTARIS TOKO ====
Total Barang: {total_barang}
Total Harga : {total_harga}
Stok Kritis : {stok_minus}
=================================""") 
    elif fitur == "0":
        program_start = False
        print("Terima Kasih Sudah Berkunjung.")
    else:
        program_start = False
        print("ERROR, Sistem otomatis keluar")