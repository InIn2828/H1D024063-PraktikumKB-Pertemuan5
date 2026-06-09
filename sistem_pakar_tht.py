import os


def bersihkan_layar():
    """Membersihkan layar terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    """Fungsi utama sistem pakar diagnosa penyakit THT"""
    # Basis Pengetahuan: Data Gejala
    gejala = {
        "G1": "Nafas abnormal",
        "G2": "Suara serak",
        "G3": "Perubahan kulit",
        "G4": "Telinga penuh",
        "G5": "Nyeri bicara menelan",
        "G6": "Nyeri tenggorokan",
        "G7": "Nyeri leher",
        "G8": "Pendarahan hidung",
        "G9": "Telinga berdenging",
        "G10": "Airliur menetes",
        "G11": "Perubahan suara",
        "G12": "Sakit kepala",
        "G13": "Nyeri pinggir hidung",
        "G14": "Serangan vertigo",
        "G15": "Getah bening",
        "G16": "Leher bengkak",
        "G17": "Hidung tersumbat",
        "G18": "Infeksi sinus",
        "G19": "Beratbadan turun",
        "G20": "Nyeri telinga",
        "G21": "Selaput lendir merah",
        "G22": "Benjolan leher",
        "G23": "Tubuh tak seimbang",
        "G24": "Bolamata bergerak",
        "G25": "Nyeri wajah",
        "G26": "Dahi sakit",
        "G27": "Batuk",
        "G28": "Tumbuh dimulut",
        "G29": "Benjolan dileher",
        "G30": "Nyeri antara mata",
        "G31": "Radang gendang telinga",
        "G32": "Tenggorokan gatal",
        "G33": "Hidung meler",
        "G34": "Tuli",
        "G35": "Mual muntah",
        "G36": "Letih lesu",
        "G37": "Demam"
    }

    # Basis Pengetahuan: Data Penyakit & Aturan Gejalanya
    penyakit = {
        "Tonsilitis": ["G37", "G12", "G5", "G27", "G6", "G21"],
        "Sinusitis Maksilaris": ["G37", "G12", "G27", "G17", "G33", "G36", "G29"],
        "Sinusitis Frontalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"],
        "Sinusitis Edmoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"],
        "Sinusitis Sfenoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G29", "G7"],
        "Abses Peritonsiler": ["G37", "G12", "G6", "G15", "G2", "G29", "G10"],
        "Faringitis": ["G37", "G5", "G6", "G7", "G15"],
        "Kanker Laring": ["G5", "G27", "G6", "G15", "G2", "G19", "G1"],
        "Deviasi Septum": ["G37", "G17", "G20", "G8", "G18", "G25"],
        "Laringitis": ["G37", "G5", "G15", "G16", "G32"],
        "Kanker Leher & Kepala": ["G5", "G22", "G8", "G28", "G3", "G11"],
        "Otitis Media Akut": ["G37", "G20", "G35", "G31"],
        "Contact Ulcers": ["G5", "G2"],
        "Abses Parafaringeal": ["G5", "G16"],
        "Barotitis Media": ["G12", "G20"],
        "Kanker Nafasoring": ["G17", "G8"],
        "Kanker Tonsil": ["G6", "G29"],
        "Neuronitis Vestibularis": ["G35", "G24"],
        "Meniere": ["G20", "G35", "G14", "G4"],
        "Tumor Syaraf Pendengaran": ["G12", "G34", "G23"],
        "Kanker Leher Metastatik": ["G29"],
        "Osteosklerosis": ["G34", "G9"],
        "Vertigo Postular": ["G24"]
    }

    bersihkan_layar()
    print("=" * 50)
    print("   SISTEM PAKAR DIAGNOSA PENYAKIT THT   ")
    print("=" * 50)
    print("\nDaftar Gejala yang tersedia:\n")

    # Menampilkan semua gejala dalam format yang rapi
    kolom = 0
    for kode, nama in gejala.items():
        print(f"{kode:<4} : {nama:<25}", end="")
        kolom += 1
        if kolom % 2 == 0:
            print()
    print("\n" + "=" * 50)

    # Meminta input pengguna
    print("\nMasukkan kode gejala yang Anda alami.")
    print("Contoh format input: G37, G12, G5, G27, G6, G21")
    input_user = input("Gejala Anda: ").upper()

    # Membersihkan input dari spasi dan memisahkannya berdasarkan koma
    gejala_dialami = [g.strip() for g in input_user.split(",")]

    # Validasi input
    gejala_valid = [g for g in gejala_dialami if g in gejala]
    if not gejala_valid:
        print("\n[!] Tidak ada kode gejala yang valid dimasukkan.")
        return

    print("\n" + "-" * 50)
    print("Gejala yang Anda rasakan:")
    for g in gejala_valid:
        print(f"- {g}: {gejala[g]}")
    print("-" * 50)

    # Proses diagnosa
    kemungkinan_penyakit = []

    for nama_penyakit, list_gejala in penyakit.items():
        # Memeriksa apakah semua gejala dari suatu penyakit ada di input user
        if all(g in gejala_valid for g in list_gejala):
            kemungkinan_penyakit.append(nama_penyakit)

    # Output Hasil
    print("\nHASIL DIAGNOSA:")
    if kemungkinan_penyakit:
        print("Berdasarkan gejala tersebut, Anda kemungkinan mengalami:")
        for p in kemungkinan_penyakit:
            print(f"> {p}")
    else:
        # Jika tidak cocok 100%, cari penyakit dengan kecocokan tertinggi
        kecocokan_tertinggi = 0
        prediksi_penyakit = []

        for nama_penyakit, list_gejala in penyakit.items():
            cocok = sum(1 for g in gejala_valid if g in list_gejala)
            if cocok > kecocokan_tertinggi:
                kecocokan_tertinggi = cocok
                prediksi_penyakit = [nama_penyakit]
            elif cocok == kecocokan_tertinggi and cocok > 0:
                prediksi_penyakit.append(nama_penyakit)

        if kecocokan_tertinggi > 0:
            print("Gejala tidak merujuk secara pasti pada satu penyakit secara penuh.")
            print("Namun, berdasarkan kemiripan gejala tertinggi, Anda mungkin mengalami:")
            for p in prediksi_penyakit:
                print(f"> {p} (Sebagian gejala cocok)")
        else:
            print("Penyakit tidak ditemukan dalam basis pengetahuan kami.")

    print("=" * 50)


if __name__ == "__main__":
    main()