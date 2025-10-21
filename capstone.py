from tabulate import tabulate
import pyinputplus as pyip

# ===== DATA BARANG ====
data_barang = [
    {
        'id': 'BRG001',
        'nama': 'ASUS ROG Strix G15',
        'kategori': 'Laptop Gaming',
        'harga': 18500000,
        'stok': 8,
        'supplier': 'ASUS ROG Store'
    },
    {
        'id': 'BRG002',
        'nama': 'Logitech G502 Hero',
        'kategori': 'Mouse Gaming',
        'harga': 550000,
        'stok': 25,
        'supplier': 'Logitech Gaming'
    },
    {
        'id': 'BRG003',
        'nama': 'Razer BlackWidow V3',
        'kategori': 'Keyboard Mechanical',
        'harga': 1850000,
        'stok': 15,
        'supplier': 'Razer Store'
    },
    {
        'id': 'BRG004',
        'nama': 'LG UltraGear 27GL850',
        'kategori': 'Monitor Gaming',
        'harga': 6500000,
        'stok': 10,
        'supplier': 'LG Electronics'
    },
    {
        'id': 'BRG005',
        'nama': 'NVIDIA RTX 4070 Ti',
        'kategori': 'VGA Card',
        'harga': 12500000,
        'stok': 5,
        'supplier': 'NVIDIA Partner'
    },
    {
        'id': 'BRG006',
        'nama': 'AMD Ryzen 7 7800X3D',
        'kategori': 'Processor',
        'harga': 6200000,
        'stok': 12,
        'supplier': 'AMD Distributor'
    },
    {
        'id': 'BRG007',
        'nama': 'HyperX Cloud II',
        'kategori': 'Headset Gaming',
        'harga': 950000,
        'stok': 30,
        'supplier': 'HyperX Official'
    }
]

def main_menu():
    """
    Fungsi untuk menampilkan menu utama sistem manajemen Toko Gaming Gear.
    User bisa memilih untuk melakukan aksi tertentu (READ/CREATE/UPDATE/DELETE).
    """
    while True:
        print("\n" + "="*50)
        print("SISTEM MANAJEMEN TOKO GAMING GEAR".center(50))
        print("="*50)
        print("1. Tampilkan Data Barang")
        print("2. Tambah Barang Baru")
        print("3. Update Data Barang")
        print("4. Hapus Data Barang")
        print("5. Transaksi Penjualan")
        print("6. Keluar")
        print("="*50)
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == '1':
            menu_read()
        elif pilihan == '2':
            menu_create()
        elif pilihan == '3':
            menu_update()
        elif pilihan == '4':
            menu_delete()
        elif pilihan == '5':
            menu_transaksi()
        elif pilihan == '6':
            print("Terima kasih telah menggunakan SISTEM MANAJEMEN TOKO GAMING GEAR!")
            break
        else:
            print("Pilihan tidak valid!")

def menu_read():
    """
    Fungsi untuk menampilkan semua data barang dalam format tabel.
    Menggunakan library tabulate untuk tampilan yang rapi.
    """
    print("\n" + "="*50)
    print("DAFTAR SEMUA BARANG".center(50))
    print("="*50)
    
    # Cek apakah ada data
    if len(data_barang) == 0:
        print("Tidak ada data barang.")
        return
    
    # Siapkan data untuk tabel
    headers = ['ID', 'Nama Barang', 'Kategori', 'Harga', 'Stok', 'Supplier']
    table_data = []
    
    # Loop setiap barang dan masukkan ke table_data
    for barang in data_barang:
        table_data.append([
            barang['id'],
            barang['nama'],
            barang['kategori'],
            f"Rp {barang['harga']:,}",  # Format harga dengan separator
            barang['stok'],
            barang['supplier']
        ])
    
    # Tampilkan tabel menggunakan tabulate
    print(tabulate(table_data, headers=headers, tablefmt='grid'))

def generate_id_barang():
    """
    Fungsi untuk generate ID barang otomatis.
    Format: BRG001, BRG002, dst.
    Mengambil ID terakhir dan increment angkanya.
    """
    if len(data_barang) == 0:
        return 'BRG001'  # ID pertama jika belum ada data
    
    # Ambil ID terakhir
    id_terakhir = data_barang[-1]['id']
    # Ambil angka dari ID (contoh: BRG001 -> 001)
    angka = int(id_terakhir[3:])
    # Increment angka
    angka_baru = angka + 1
    # Format ke ID baru dengan leading zero
    id_baru = f'BRG{angka_baru:03d}'
    
    return id_baru

def menu_create():
    """
    Fungsi untuk menambahkan barang baru ke data_barang.
    Dengan validasi input dan konfirmasi sebelum menyimpan.
    """
    print("\n" + "="*50)
    print("TAMBAH BARANG BARU".center(50))
    print("="*50)
    
    # Generate ID otomatis
    id_baru = generate_id_barang()
    print(f"ID Barang (otomatis): {id_baru}")
    
    # Input nama barang
    nama = input("Nama Barang: ").strip()
    if nama == "":
        print("Nama barang tidak boleh kosong!")
        return
    
    # Input kategori
    kategori = input("Kategori: ").strip()
    if kategori == "":
        print("Kategori tidak boleh kosong!")
        return
    
    # Input harga dengan validasi (tidak boleh negatif)
    try:
        harga = pyip.inputInt("Harga (Rp): ", min=0)
    except:
        print("Input harga tidak valid!")
        return
    
    # Input stok dengan validasi (harus integer, tidak negatif)
    try:
        stok = pyip.inputInt("Stok: ", min=0)
    except:
        print("Input stok tidak valid!")
        return
    
    # Input supplier
    supplier = input("Supplier: ").strip()
    if supplier == "":
        print("Supplier tidak boleh kosong!")
        return
    
    # Tampilkan data yang akan disimpan
    print("\n" + "-"*50)
    print("DATA YANG AKAN DISIMPAN:")
    print("-"*50)
    print(f"ID Barang  : {id_baru}")
    print(f"Nama       : {nama}")
    print(f"Kategori   : {kategori}")
    print(f"Harga      : Rp {harga:,}")
    print(f"Stok       : {stok}")
    print(f"Supplier   : {supplier}")
    print("-"*50)
    
    # Konfirmasi sebelum menyimpan
    konfirmasi = input("Simpan data ini? (y/n): ").lower()
    
    if konfirmasi == 'y':
        # Buat dictionary barang baru
        barang_baru = {
            'id': id_baru,
            'nama': nama,
            'kategori': kategori,
            'harga': harga,
            'stok': stok,
            'supplier': supplier
        }
        
        # Tambahkan ke data_barang
        data_barang.append(barang_baru)
        print("\n✓ Data berhasil disimpan!")
    else:
        print("\n✗ Data tidak disimpan.")

def cari_barang_by_id(id_barang):
    """
    Fungsi untuk mencari barang berdasarkan ID.
    Return: dictionary barang jika ditemukan, None jika tidak ditemukan.
    """
    for barang in data_barang:
        if barang['id'] == id_barang:
            return barang
    return None

def menu_update():
    """
    Fungsi untuk mengupdate data barang tertentu.
    User bisa memilih kolom mana yang ingin diupdate.
    """
    print("\n" + "="*50)
    print("UPDATE DATA BARANG".center(50))
    print("="*50)
    
    # Tampilkan daftar barang terlebih dahulu
    menu_read()
    
    # Input ID barang yang ingin diupdate
    id_barang = input("\nMasukkan ID Barang yang ingin diupdate (atau 'batal' untuk kembali): ").strip().upper()
    
    if id_barang.lower() == 'batal':
        return
    
    # Cari barang berdasarkan ID
    barang = cari_barang_by_id(id_barang)
    
    if barang is None:
        print(f"✗ Barang dengan ID {id_barang} tidak ditemukan!")
        return
    
    # Tampilkan data barang yang akan diupdate
    print("\n" + "-"*50)
    print("DATA BARANG SAAT INI:")
    print("-"*50)
    print(f"ID Barang  : {barang['id']}")
    print(f"Nama       : {barang['nama']}")
    print(f"Kategori   : {barang['kategori']}")
    print(f"Harga      : Rp {barang['harga']:,}")
    print(f"Stok       : {barang['stok']}")
    print(f"Supplier   : {barang['supplier']}")
    print("-"*50)
    
    # Menu pilihan kolom yang ingin diupdate
    while True:
        print("\n" + "="*50)
        print("PILIH DATA YANG INGIN DIUBAH".center(50))
        print("="*50)
        print("1. Nama Barang")
        print("2. Kategori")
        print("3. Harga")
        print("4. Stok (Tambah/Kurang)")
        print("5. Supplier")
        print("6. Selesai Update")
        print("="*50)
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == '1':
            # Update nama
            nama_baru = input(f"Nama baru (sekarang: {barang['nama']}): ").strip()
            if nama_baru != "":
                barang['nama'] = nama_baru
                print("✓ Nama berhasil diupdate!")
            else:
                print("✗ Nama tidak boleh kosong!")
                
        elif pilihan == '2':
            # Update kategori
            kategori_baru = input(f"Kategori baru (sekarang: {barang['kategori']}): ").strip()
            if kategori_baru != "":
                barang['kategori'] = kategori_baru
                print("✓ Kategori berhasil diupdate!")
            else:
                print("✗ Kategori tidak boleh kosong!")
                
        elif pilihan == '3':
            # Update harga
            try:
                harga_baru = pyip.inputInt(f"Harga baru (sekarang: Rp {barang['harga']:,}): ", min=0)
                barang['harga'] = harga_baru
                print("✓ Harga berhasil diupdate!")
            except:
                print("✗ Input harga tidak valid!")
                
        elif pilihan == '4':
            # Update stok dengan sistem tambah/kurang
            print(f"\nStok saat ini: {barang['stok']}")
            print("1. Tambah stok")
            print("2. Kurangi stok")
            print("3. Set stok baru")
            
            pilihan_stok = input("Pilih (1-3): ")
            
            if pilihan_stok == '1':
                # Tambah stok
                try:
                    jumlah = pyip.inputInt("Jumlah yang ditambahkan: ", min=1)
                    barang['stok'] += jumlah
                    print(f"✓ Stok berhasil ditambah! Stok sekarang: {barang['stok']}")
                except:
                    print("✗ Input tidak valid!")
                    
            elif pilihan_stok == '2':
                # Kurangi stok
                try:
                    jumlah = pyip.inputInt("Jumlah yang dikurangi: ", min=1)
                    if barang['stok'] >= jumlah:
                        barang['stok'] -= jumlah
                        print(f"✓ Stok berhasil dikurangi! Stok sekarang: {barang['stok']}")
                    else:
                        print(f"✗ Stok tidak cukup! Stok tersedia: {barang['stok']}")
                except:
                    print("✗ Input tidak valid!")
                    
            elif pilihan_stok == '3':
                # Set stok baru
                try:
                    stok_baru = pyip.inputInt("Stok baru: ", min=0)
                    barang['stok'] = stok_baru
                    print(f"✓ Stok berhasil diupdate! Stok sekarang: {barang['stok']}")
                except:
                    print("✗ Input tidak valid!")
            else:
                print("✗ Pilihan tidak valid!")
                
        elif pilihan == '5':
            # Update supplier
            supplier_baru = input(f"Supplier baru (sekarang: {barang['supplier']}): ").strip()
            if supplier_baru != "":
                barang['supplier'] = supplier_baru
                print("✓ Supplier berhasil diupdate!")
            else:
                print("✗ Supplier tidak boleh kosong!")
                
        elif pilihan == '6':
            # Selesai update
            print("\n✓ Update data selesai!")
            break
        else:
            print("✗ Pilihan tidak valid!")

def menu_delete():
    """
    Fungsi untuk menghapus data barang dari data_barang.
    Menampilkan data yang akan dihapus dan meminta konfirmasi.
    """
    print("\n" + "="*50)
    print("HAPUS DATA BARANG".center(50))
    print("="*50)
    
    # Tampilkan daftar barang terlebih dahulu
    menu_read()
    
    # Input ID barang yang ingin dihapus
    id_barang = input("\nMasukkan ID Barang yang ingin dihapus (atau 'batal' untuk kembali): ").strip().upper()
    
    if id_barang.lower() == 'batal':
        return
    
    # Cari barang berdasarkan ID
    barang = cari_barang_by_id(id_barang)
    
    if barang is None:
        print(f"✗ Barang dengan ID {id_barang} tidak ditemukan!")
        return
    
    # Tampilkan data barang yang akan dihapus
    print("\n" + "-"*50)
    print("DATA BARANG YANG AKAN DIHAPUS:")
    print("-"*50)
    print(f"ID Barang  : {barang['id']}")
    print(f"Nama       : {barang['nama']}")
    print(f"Kategori   : {barang['kategori']}")
    print(f"Harga      : Rp {barang['harga']:,}")
    print(f"Stok       : {barang['stok']}")
    print(f"Supplier   : {barang['supplier']}")
    print("-"*50)
    
    # Konfirmasi penghapusan
    print("\n⚠️  PERHATIAN: Data yang dihapus tidak dapat dikembalikan!")
    konfirmasi = input("Apakah Anda yakin ingin menghapus data ini? (y/n): ").lower()
    
    if konfirmasi == 'y':
        # Hapus barang dari list
        data_barang.remove(barang)
        print("\n✓ Data berhasil dihapus!")
    else:
        print("\n✗ Penghapusan dibatalkan.")


# Variable global untuk keranjang belanja
keranjang = []

def menu_transaksi():
    """
    Fungsi untuk menampilkan menu transaksi penjualan.
    User bisa menambah barang ke keranjang dan melakukan checkout.
    """
    while True:
        print("\n" + "="*50)
        print("MENU TRANSAKSI PENJUALAN".center(50))
        print("="*50)
        print("1. Tambah Barang ke Keranjang")
        print("2. Lihat Keranjang")
        print("3. Hapus Barang dari Keranjang")
        print("4. Checkout")
        print("5. Kembali ke Menu Utama")
        print("="*50)
        
        pilihan = input("Pilih menu (1-5): ")
        
        if pilihan == '1':
            tambah_ke_keranjang()
        elif pilihan == '2':
            tampilkan_keranjang()
        elif pilihan == '3':
            hapus_dari_keranjang()
        elif pilihan == '4':
            checkout()
        elif pilihan == '5':
            break
        else:
            print("Pilihan tidak valid!")

def tambah_ke_keranjang():
    """
    Fungsi untuk menambahkan barang ke keranjang belanja.
    Validasi stok dan jumlah pembelian.
    """
    print("\n" + "="*50)
    print("TAMBAH BARANG KE KERANJANG".center(50))
    print("="*50)
    
    # Tampilkan daftar barang
    menu_read()
    
    # Input ID barang
    id_barang = input("\nMasukkan ID Barang (atau 'batal' untuk kembali): ").strip().upper()
    
    if id_barang.lower() == 'batal':
        return
    
    # Cari barang
    barang = cari_barang_by_id(id_barang)
    
    if barang is None:
        print(f"✗ Barang dengan ID {id_barang} tidak ditemukan!")
        return
    
    # Tampilkan info barang
    print("\n" + "-"*50)
    print(f"Nama       : {barang['nama']}")
    print(f"Harga      : Rp {barang['harga']:,}")
    print(f"Stok       : {barang['stok']}")
    print("-"*50)
    
    # Cek stok
    if barang['stok'] == 0:
        print("✗ Stok barang habis!")
        return
    
    # Input jumlah
    try:
        jumlah = pyip.inputInt(f"Jumlah (max {barang['stok']}): ", min=1, max=barang['stok'])
    except:
        print("✗ Input tidak valid!")
        return
    
    # Cek apakah barang sudah ada di keranjang
    barang_di_keranjang = None
    for item in keranjang:
        if item['id'] == id_barang:
            barang_di_keranjang = item
            break
    
    if barang_di_keranjang:
        # Update jumlah jika sudah ada
        total_jumlah = barang_di_keranjang['jumlah'] + jumlah
        if total_jumlah <= barang['stok']:
            barang_di_keranjang['jumlah'] = total_jumlah
            print(f"✓ Jumlah {barang['nama']} di keranjang diupdate menjadi {total_jumlah}")
        else:
            print(f"✗ Stok tidak cukup! Maksimal: {barang['stok']}")
    else:
        # Tambah barang baru ke keranjang
        item_keranjang = {
            'id': barang['id'],
            'nama': barang['nama'],
            'harga': barang['harga'],
            'jumlah': jumlah,
            'subtotal': barang['harga'] * jumlah
        }
        keranjang.append(item_keranjang)
        print(f"✓ {barang['nama']} berhasil ditambahkan ke keranjang!")

def tampilkan_keranjang():
    """
    Fungsi untuk menampilkan isi keranjang belanja.
    """
    print("\n" + "="*50)
    print("KERANJANG BELANJA".center(50))
    print("="*50)
    
    if len(keranjang) == 0:
        print("Keranjang kosong.")
        return
    
    # Siapkan data untuk tabel
    headers = ['No', 'ID', 'Nama Barang', 'Harga', 'Jumlah', 'Subtotal']
    table_data = []
    total = 0
    
    for idx, item in enumerate(keranjang, 1):
        table_data.append([
            idx,
            item['id'],
            item['nama'],
            f"Rp {item['harga']:,}",
            item['jumlah'],
            f"Rp {item['subtotal']:,}"
        ])
        total += item['subtotal']
    
    # Tampilkan tabel
    print(tabulate(table_data, headers=headers, tablefmt='grid'))
    print("\n" + "="*50)
    print(f"TOTAL: Rp {total:,}".rjust(50))
    print("="*50)

def hapus_dari_keranjang():
    """
    Fungsi untuk menghapus barang dari keranjang.
    """
    print("\n" + "="*50)
    print("HAPUS DARI KERANJANG".center(50))
    print("="*50)
    
    if len(keranjang) == 0:
        print("Keranjang kosong.")
        return
    
    # Tampilkan keranjang
    tampilkan_keranjang()
    
    # Input nomor item yang ingin dihapus
    try:
        nomor = pyip.inputInt("\nMasukkan nomor item yang ingin dihapus (atau 0 untuk batal): ", min=0, max=len(keranjang))
    except:
        print("✗ Input tidak valid!")
        return
    
    if nomor == 0:
        return
    
    # Hapus item
    item_dihapus = keranjang.pop(nomor - 1)
    print(f"✓ {item_dihapus['nama']} berhasil dihapus dari keranjang!")

def checkout():
    """
    Fungsi untuk melakukan checkout dan pembayaran.
    Mengurangi stok barang dan mengosongkan keranjang.
    """
    print("\n" + "="*50)
    print("CHECKOUT".center(50))
    print("="*50)
    
    if len(keranjang) == 0:
        print("Keranjang kosong. Tidak ada yang bisa dicheckout.")
        return
    
    # Tampilkan keranjang
    tampilkan_keranjang()
    
    # Hitung total
    total = sum(item['subtotal'] for item in keranjang)
    
    # Konfirmasi checkout
    konfirmasi = input("\nLanjutkan ke pembayaran? (y/n): ").lower()
    
    if konfirmasi != 'y':
        print("✗ Checkout dibatalkan.")
        return
    
    # Input pembayaran
    print("\n" + "-"*50)
    print(f"Total yang harus dibayar: Rp {total:,}")
    print("-"*50)
    
    try:
        bayar = pyip.inputInt("Masukkan jumlah pembayaran: Rp ", min=total)
    except:
        print("✗ Pembayaran dibatalkan.")
        return
    
    # Hitung kembalian
    kembalian = bayar - total
    
    # Update stok barang
    for item in keranjang:
        barang = cari_barang_by_id(item['id'])
        if barang:
            barang['stok'] -= item['jumlah']
    
    # Cetak struk
    print("\n" + "="*50)
    print("STRUK PEMBAYARAN".center(50))
    print("="*50)
    
    headers = ['Nama Barang', 'Jumlah', 'Harga', 'Subtotal']
    table_data = []
    
    for item in keranjang:
        table_data.append([
            item['nama'],
            item['jumlah'],
            f"Rp {item['harga']:,}",
            f"Rp {item['subtotal']:,}"
        ])
    
    print(tabulate(table_data, headers=headers, tablefmt='grid'))
    print("\n" + "-"*50)
    print(f"Total       : Rp {total:,}")
    print(f"Bayar       : Rp {bayar:,}")
    print(f"Kembalian   : Rp {kembalian:,}")
    print("-"*50)
    print("Terima kasih telah berbelanja!".center(50))
    print("="*50)
    
    # Kosongkan keranjang
    keranjang.clear()

main_menu()