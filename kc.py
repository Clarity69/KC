def main():
    data_mhs = [
        {"nama": "Taro",  "kehadiran": "Tinggi", "tugas": "Lengkap", "persen": 95},
        {"nama": "Tika",  "kehadiran": "Rendah", "tugas": "Tidak Lengkap", "persen": 40},
        {"nama": "Bram",  "kehadiran": "Tinggi", "tugas": "Tidak Lengkap", "persen": 85},
        {"nama": "Zaldy", "kehadiran": "Rendah", "tugas": "Lengkap", "persen": 55},
        {"nama": "Amanda Zahra", "kehadiran": "Tinggi", "tugas": "Lengkap", "persen": 100}
    ]

    # Header Tabel
    print("\n" + "="*95)
    print(f"{'DATABASE PRESENSI MAHASISWA - STITEK BONTANG':^95}")
    print("="*95)
    print(f"{'NAMA':<20} | {'ABSEN':<10} | {'TUGAS':<15} | {'STATUS':<12} | {'GRADE':<8} | {'KETERANGAN'}")
    print("-" * 95)

    count_aktif = 0
    count_nonaktif = 0

    for mhs in data_mhs:
        if mhs["kehadiran"] == "Tinggi":
            status = "AKTIF"
            count_aktif += 1
        else:
            status = "NON-AKTIF"
            count_nonaktif += 1

        keterangan = "Mahasiswa Disiplin" if (mhs["kehadiran"] == "Tinggi" and mhs["tugas"] == "Lengkap") else "-"

        # FITUR TAMBAHAN: Klasifikasi Grade Berdasarkan Nilai Persentase [cite: 38, 44]
        if mhs["persen"] >= 90:
            grade = "A"
        elif mhs["persen"] >= 70:
            grade = "B"
        else:
            grade = "E"

        print(f"{mhs['nama']:<20} | {mhs['kehadiran']:<10} | {mhs['tugas']:<15} | {status:<12} | {grade:<8} | {keterangan}")

    # Footer / Rekapitulasi [cite: 47]
    print("="*95)
    print(f" TOTAL MAHASISWA AKTIF     : {count_aktif}")
    print(f" TOTAL MAHASISWA NON-AKTIF : {count_nonaktif}")
    print(f" TOTAL DATA TERECORD       : {len(data_mhs)}")
    print("="*95 + "\n")

if __name__ == "__main__":
    main()