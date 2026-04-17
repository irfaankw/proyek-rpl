# LATIHAN 6

def menu_tersedia():
    print(f"{'MANAJEMEN DATA MAHASISWA':^50}")
    print("=" * 50)
    print("1. Tambah Mahasiswa Baru")
    print("2. Ubah IPK Mahasiswa")
    print("3. Hapus Mahasiswa")
    print("4. Tampilkan Semua Mahasiswa")
    print("5. Keluar\n")

def data_mahasiswa():
    print("-" * 72)
    print(f"| {'DATA MAHASISWA UMKT':^68} |")
    print("-" * 72)
    print(f"| {'KODE'} | {'NAMA MAHASISWA':^23} | {'JURUSAN':^15} | {'IPK':^17} |")
    print("-" * 72)

mahasiswa = {
    "M001": {"nama": "Rina", "jurusan": "Informatika", "ipk": 3.75},
    "M002": {"nama": "Andi", "jurusan": "Sistem Informasi", "ipk": 3.40}
}

menu_tersedia()

while True:
    menu = input("Silakan pilih menu (1-5): ").strip()
    print(f"\nPilih menu (1-5): {menu}")

    if menu == "1":
        kode = input("Masukkan kode mahasiswa baru: ").strip().upper()
        if kode in mahasiswa:
            print(f"Kode mahasiswa '{kode}' sudah digunakan.")
            continue
        if kode == "":
            print("Kode mahasiswa wajib diisi!")
            continue
        nama = input("Masukkan nama mahasiswa baru: ").strip().title()
        if nama == "":
            print("Nama mahasiswa tidak boleh kosong!")
            continue
        jurusan = input("Masukkan jurusan mahasiswa baru: ").strip().title()
        if jurusan == "":
            print("Jurusan mahasiswa tidak boleh kosong!")
            continue
        ipk = float(input("Masukkan IPK mahasiswa baru: "))
        mahasiswa[kode] = {'nama': nama, 'jurusan': jurusan, 'ipk': ipk}
        print("\nMAHASISWA BARU", 24 * "=")
        print(f"Kode Mahasiswa Baru   : {kode}")
        print(f"Nama Mahasiswa Baru   : {nama}")
        print(f"Jurusan Mahasiswa Baru: {jurusan}")
        print(f"IPK Mahasiswa Baru    : {ipk:.2f}")
        print("Mahasiswa baru berhasil ditambahkan ✅")

    elif menu == "2":
        kode_ipk = input("Masukkan kode mahasiswa: ").strip().upper()
        if kode_ipk not in mahasiswa:
            print(f"Kode mahasiswa '{kode_ipk}' tidak ditemukan.")
            continue
        ipk_baru = float(input("Masukkan IPK terbaru: "))
        print("PEMBARUAN DATA MAHASISWA", 10 * "=")
        print(f"IPK Sebelum : {mahasiswa[kode_ipk]['ipk']:.2f}")
        mahasiswa[kode_ipk]['ipk'] = ipk_baru
        print(f"IPK Sesudah : {ipk_baru:.2f}")
        print("IPK mahasiswa berhasil diperbarui ✅")

    elif menu == "3":
        print("PENGHAPUSAN MAHASISWA", 13 * "=")
        kode_hapus = input("Masukkan kode mahasiswa yang ingin dihapus: ").strip().upper()
        if kode_hapus in mahasiswa:
            nilai = mahasiswa.pop(kode_hapus)
            print(f"Kode Mahasiswa   : {kode_hapus}")
            print(f"Nama Mahasiswa   : {nilai['nama']}")
            print(f"Jurusan Mahasiswa: {nilai['jurusan']}")
            print(f"IPK Mahasiswa    : {nilai['ipk']:.2f}")
            print(f"Mahasiswa {kode_hapus} berhasil dihapus ✅")
        else:
            print(f"Mahasiswa {kode_hapus} tidak ditemukan.")

    elif menu == "4":
        data_mahasiswa()
        for kode, detail in mahasiswa.items():
            print(f"| {kode} | {detail['nama']:<23} | {detail['jurusan']:<15} | {detail['ipk']:<17.2f} |")
        print("-" * 72)

    elif menu == "5":
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia!")