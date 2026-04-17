# PROJECT: MANAJEMEN DATA MAHASISWA (CLEAN CODE VERSION)

# 1. KONSTANTA (Mencegah Magic Numbers) [cite: 40, 49]
WIDTH_MENU = 50
WIDTH_TABLE = 72
TABLE_LINE = "-" * WIDTH_TABLE

# 2. DATABASE (Data Awal)
mahasiswa_db = {
    "M001": {"nama": "Rina", "jurusan": "Informatika", "ipk": 3.75},
    "M002": {"nama": "Andi", "jurusan": "Sistem Informasi", "ipk": 3.40}
}

# 3. FUNGSI PENDUKUNG (Single Responsibility) 
def tampilkan_menu():
    """Menampilkan pilihan menu utama."""
    print(f"\n{'MANAJEMEN DATA MAHASISWA':^{WIDTH_MENU}}")
    print("=" * WIDTH_MENU)
    print("1. Tambah Mahasiswa Baru")
    print("2. Ubah IPK Mahasiswa")
    print("3. Hapus Mahasiswa")
    print("4. Tampilkan Semua Mahasiswa")
    print("5. Keluar\n")

def tampilkan_header_tabel():
    """Mencetak header tabel mahasiswa."""
    print(TABLE_LINE)
    print(f"| {'KODE'} | {'NAMA MAHASISWA':^23} | {'JURUSAN':^15} | {'IPK':^17} |")
    print(TABLE_LINE)

def validasi_input_teks(prompt, pesan_error):
    """Fungsi pembantu untuk validasi input string agar tidak kosong (DRY)."""
    while True:
        data = input(prompt).strip()
        if data:
            return data
        print(f"Error: {pesan_error}")

# 4. FUNGSI LOGIKA UTAMA (Clean Code Implementation) [cite: 184]
def tambah_mahasiswa():
    kode = input("Masukkan kode mahasiswa baru: ").strip().upper()
    if kode in mahasiswa_db:
        print(f"Error: Kode '{kode}' sudah digunakan.")
        return

    try:
        nama = validasi_input_teks("Nama: ", "Nama tidak boleh kosong!").title()
        jurusan = validasi_input_teks("Jurusan: ", "Jurusan tidak boleh kosong!").title()
        ipk = float(input("IPK: ")) # Error Handling: ditangkap oleh ValueError 
        
        mahasiswa_db[kode] = {'nama': nama, 'jurusan': jurusan, 'ipk': ipk}
        print(f"Mahasiswa {nama} berhasil ditambahkan ✅")
    except ValueError:
        print("Error: IPK harus berupa angka (contoh: 3.5)!")

def tampilkan_semua_mahasiswa():
    tampilkan_header_tabel()
    for kode, detail in mahasiswa_db.items():
        print(f"| {kode} | {detail['nama']:<23} | {detail['jurusan']:<15} | {detail['ipk']:<17.2f} |")
    print(TABLE_LINE)

# 5. MAIN LOOP
def main():
    while True:
        tampilkan_menu()
        pilihan = input("Silakan pilih menu (1-5): ").strip()

        if pilihan == "1":
            tambah_mahasiswa()
        elif pilihan == "4":
            tampilkan_semua_mahasiswa()
        elif pilihan == "5":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Fitur sedang dikembangkan atau input tidak valid.")

if __name__ == "__main__":
    main()