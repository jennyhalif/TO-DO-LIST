tugas = []

while True:
    print("\n=== TO-DO LIST JENNY ===")
    print("1. 📋 Lihat Tugas")
    print("2. ➕ Tambah Tugas")
    print("3. 🗑️ Hapus Tugas")
    print("4. ❌ Keluar")

    pilihan = input("Pilih menu (1-4): ")

    if pilihan == "1":
        if len(tugas) == 0:
            print("Belum ada tugas.")
        else:
            for i, item in enumerate(tugas, start=1):
                print(f"{i}. {item}")

    elif pilihan == "2":
        tugas_baru = input("Masukkan tugas: ")
        tugas.append(tugas_baru)
        print("Tugas berhasil ditambahkan!")
        
    elif pilihan == "3":
        if len(tugas) == 0:
            print("Belum ada tugas yang bisa dihapus.") 
        else:
            for i, item in enumerate(tugas, start=1):
                print(f"{i}. {item}")
                
            nomor = int(input("Pilih nomor tugas yang akan dihapus: "))
            tugas.pop(nomor - 1)
            print("Tugas berhasil dihapus!")
            
    elif pilihan == "4":
        print("Program selesai.")
        break