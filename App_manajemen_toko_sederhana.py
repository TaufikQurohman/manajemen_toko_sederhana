# ============================
# SISTEM MANAJEMEN TOKO ONLINE
# Dengan fitur:
# - Tambah produk
# - Lihat produk
# - Tambah ke keranjang
# - Checkout (diskon otomatis + ongkir otomatis)
# ============================

# Class Produk untuk menyimpan informasi setiap produk
class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama      # Nama barang
        self.harga = harga    # Harga barang
        self.stok = stok      # Jumlah stok barang


# Class utama toko online
class TokoOnline:
    def __init__(self):
        self.daftar_produk = {}   # Menyimpan produk dalam dictionary
        self.keranjang = []        # Menyimpan item belanja

    # Tambahkan produk ke katalog toko
    def tambah_produk(self, nama, harga, stok):
        self.daftar_produk[nama] = Produk(nama, harga, stok)
        print(f"Produk '{nama}' berhasil ditambahkan!")

    # Menampilkan daftar semua produk
    def lihat_produk(self):
        print("\n--- Daftar Produk ---")

        if not self.daftar_produk:
            print("Belum ada produk.")
            return

        # Loop untuk menampilkan produk
        for p in self.daftar_produk.values():
            print(f"{p.nama} | Harga: Rp{p.harga} | Stok: {p.stok}")
        print()

    # Menambahkan barang ke keranjang
    def tambah_ke_keranjang(self, nama, jumlah):
        # Cek apakah produk ada
        if nama not in self.daftar_produk:
            print("Produk tidak ditemukan!")
            return

        produk = self.daftar_produk[nama]

        # Cek stok cukup atau tidak
        if jumlah > produk.stok:
            print("Stok tidak cukup!")
            return

        # Masukkan ke keranjang & kurangi stok
        self.keranjang.append((produk, jumlah))
        produk.stok -= jumlah
        print(f"{jumlah} x {nama} ditambahkan ke keranjang!")

    # Aturan diskon otomatis berdasarkan total belanja (subtotal)
    def hitung_diskon(self, subtotal):
        if subtotal >= 100_000:
            return 10   # 10% diskon
        elif subtotal >= 50_000:
            return 5    # 5% diskon
        return 0        # Tidak dapat diskon

    # Aturan ongkir otomatis
    def hitung_ongkir(self, subtotal):
        # Gratis ongkir jika belanja >= 150 ribu
        return 0 if subtotal >= 150_000 else 10_000

    # Proses checkout
    def checkout(self):
        print("\n--- Checkout ---")

        # Jika keranjang kosong
        if not self.keranjang:
            print("Keranjang masih kosong!")
            return

        subtotal = 0  # Total sebelum diskon & ongkir

        # Hitung subtotal semua item
        for produk, jumlah in self.keranjang:
            total_item = produk.harga * jumlah
            subtotal += total_item
            print(f"{produk.nama} x {jumlah} = Rp{total_item}")

        print(f"\nSubtotal: Rp{subtotal}")

        # Hitung diskon otomatis
        diskon_persen = self.hitung_diskon(subtotal)
        diskon = subtotal * (diskon_persen / 100)
        subtotal_setelah_diskon = subtotal - diskon
        print(f"Diskon ({diskon_persen}%): -Rp{int(diskon)}")

        # Hitung ongkir otomatis
        ongkir = self.hitung_ongkir(subtotal)
        print(f"Ongkos Kirim: Rp{ongkir}")

        # Total akhir
        total = subtotal_setelah_diskon + ongkir
        print(f"\nTotal Bayar: Rp{int(total)}")
        print("Terima kasih sudah belanja!")
        return total
    
    # ============================
# PROGRAM UTAMA (MENU)
# ============================

toko = TokoOnline()

# Program berjalan terus sampai user memilih keluar
while True:
    print("""
======== MENU TOKO ONLINE ========
1. Tambah Produk
2. Lihat Produk
3. Tambah ke Keranjang
4. Checkout
5. Keluar
""")

    pilihan = input("Pilih menu (1-5): ")

    # Tambah produk baru
    if pilihan == "1":
        nama = input("Nama produk: ")
        harga = int(input("Harga produk: "))
        stok = int(input("Stok produk: "))
        toko.tambah_produk(nama, harga, stok)

    # Lihat daftar produk
    elif pilihan == "2":
        toko.lihat_produk()

    # Tambah barang ke keranjang
    elif pilihan == "3":
        nama = input("Nama produk: ")
        jumlah = int(input("Jumlah: "))
        toko.tambah_ke_keranjang(nama, jumlah)

    # Checkout
    elif pilihan == "4":
        toko.checkout()

    # Keluar dari program
    elif pilihan == "5":
        print("Program selesai. Terima kasih!")
        break

    # Jika input salah
    else:
        print("Pilihan tidak valid!")