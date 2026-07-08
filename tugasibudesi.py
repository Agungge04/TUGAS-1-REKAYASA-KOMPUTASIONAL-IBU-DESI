import random
import string


# DATABASE KAMUS BANJAR 
kamus_daerah = {
    "ULUN": "AKU",
    "IKAM": "KAMU",
    "BANYU": "AIR",
    "KAWA": "BISA",
    "KADA": "TIDAK",
    "SAMPIAN": "ANDA",
    "HAKUN": "SUKA",
    "KARAS": "KERAS",
    "LAWAS": "LAMA",
    "IWAK": "IKAN"
}

class AlgoritmaGenetikaKamus:
    def __init__(self, target_word, mutation_rate=0.1):
        self.target = target_word.upper()
        self.mutation_rate = mutation_rate
        self.genes = string.ascii_uppercase
        
        # State Data per Tahapan GA
        self.populasi = []
        self.pop_size = 0
        self.fitness_scores = []
        self.selected_parents = []
        self.offspring = []

    def input_populasi_manual(self):
        self.populasi = []
        print("\n" + "="*50)
        print(" INPUT DATA POPULASI AWAL (MANUAL) ".center(50, "="))
        print(f" Target Kata : {self.target}")
        print(f" Ketentuan   : Setiap kata harus PAS {len(self.target)} huruf.")
        print(" Ketik 'SELESAI' jika pengisian data sudah cukup.")
        print("="*50)
        
        count = 1
        while True:
            individu = input(f" -> Masukkan kata ke-{count}: ").upper().strip()
            
            if individu == "SELESAI":
                if len(self.populasi) < 2:
                    print(" [!] Error: Masukkan minimal 2 kata agar bisa disilangkan!")
                    continue
                break
                
            if len(individu) != len(self.target):
                print(f" [!] Salah: Panjang harus {len(self.target)} karakter! Coba lagi.")
            elif not individu.isalpha():
                print(" [!] Salah: Input harus berupa huruf biasa (A-Z)! Coba lagi.")
            else:
                self.populasi.append(individu)
                count += 1
                
        self.pop_size = len(self.populasi)
        print("-"*50)
        print(f" >>> Berhasil menyimpan {self.pop_size} individu populasi awal.")
        print("="*50)

    def tampilkan_populasi(self):
        print("\n" + "="*50)
        print(" DATA POPULASI SEKARANG ".center(50, "="))
        for idx, ind in enumerate(self.populasi, 1):
            print(f"  [{idx}] {ind}")
        print("="*50)

    def hitung_fitness(self):
        self.fitness_scores = []
        print("\n" + "="*50)
        print(" EVALUASI SKOR FITNESS (KECOCOKAN HURUF) ".center(50, "="))
        print(f" Target Pencarian: {self.target}")
        print("-"*50)
        
        for idx, individu in enumerate(self.populasi, 1):
            score = sum(1 for i, j in zip(individu, self.target) if i == j)
            self.fitness_scores.append(score)
            
            visual = " ".join([f"({i})" if i == j else f" {i} " for i, j in zip(individu, self.target)])
            print(f"  [{idx}] {visual}  -> Skor: {score} / {len(self.target)}")
        print("="*50)

    def seleksi_roulette(self):
        total_fitness = sum(self.fitness_scores)
        print("\n" + "="*50)
        print(" PROSES SELEKSI ROULETTE WHEEL ".center(50, "="))
        
        if total_fitness == 0:
            # Jika semua fitness 0, beri peluang rata untuk semua
            probabilities = [1 / self.pop_size] * self.pop_size
        else:
            probabilities = [f / total_fitness for f in self.fitness_scores]
        
        for idx, (ind, prob) in enumerate(zip(self.populasi, probabilities), 1):
            print(f"  [{idx}] {ind} -> Probabilitas Terpilih: {prob*100:.1f}%")
            
        # Memilih induk baru berdasarkan bobot probabilitas roulette wheel
        self.selected_parents = random.choices(
            self.populasi, weights=probabilities, k=self.pop_size
        )
        print("-"*50)
        print(" >>> Hasil Seleksi Induk (Parents) Terpilih:")
        for idx, p in enumerate(self.selected_parents, 1):
            print(f"  * Induk {idx}: {p}")
        print("="*50)

    def crossover(self):
        self.offspring = []
        print("\n" + "="*50)
        print(" PROSES KAWIN SILANG (CROSSOVER) ".center(50, "="))
        
        point = len(self.target) // 2 if len(self.target) > 1 else 1
        print(f" Titik Potong (Crossover Point): Indeks ke-{point}")
        print("-"*50)
        
        for i in range(0, len(self.selected_parents), 2):
            p1 = self.selected_parents[i]
            p2 = self.selected_parents[i+1] if i+1 < len(self.selected_parents) else self.selected_parents[0]
            
            c1 = p1[:point] + p2[point:]
            c2 = p2[:point] + p1[point:]
            
            print(f"  Silang: {p1[:point]}[+]{p1[point:]}  X  {p2[:point]}[+]{p2[point:]}")
            print(f"   ↳ Anak A: {c1}")
            print(f"   ↳ Anak B: {c2}\n")
            
            self.offspring.append(c1)
            self.offspring.append(c2)
        
        self.offspring = self.offspring[:self.pop_size]
        print("="*50)

    def mutasi(self):
        print("\n" + "="*50)
        print(" PROSES MUTASI GEN (ACAK HURUF) ".center(50, "="))
        print(f" Probabilitas Mutasi Per Kata: {self.mutation_rate * 100}%")
        print("-"*50)
        
        for i in range(len(self.offspring)):
            asal = self.offspring[i]
            if random.random() < self.mutation_rate:
                kromosom = list(asal)
                idx = random.randint(0, len(kromosom) - 1)
                huruf_lama = kromosom[idx]
                huruf_baru = random.choice(self.genes)
                kromosom[idx] = huruf_baru
                self.offspring[i] = "".join(kromosom)
                print(f"  [!] MUTASI pada {asal}: Posisi {idx} ('{huruf_lama}' ➔ '{huruf_baru}') ➔ {self.offspring[i]}")
            else:
                print(f"  [-] Kata {asal} aman (tidak mengalami mutasi).")
        print("="*50)

    def buat_generasi_baru(self):
        self.populasi = self.offspring.copy()
        print("\n" + "="*50)
        print(" GENERASI BARU BERHASIL DISIMPAN ".center(50, "="))
        print(" Populasi sekarang diperbarui menggunakan data anak hasil mutasi.")
        print("-"*50)
        for idx, ind in enumerate(self.populasi, 1):
            print(f"  Individu Baru [{idx}]: {ind}")
        print("="*50)


def cetak_menu_utama():
    print("\n" + "="*50)
    print(" PROGRAM ALGORITMA GENETIKA - KAMUS BANJAR".center(50, " "))
    print("="*50)
    print("  1. Lihat Daftar Kamus")
    print("  2. Cari & Kunci Kata Target")
    print("  3. Input Populasi Awal")
    print("  4. Lihat Populasi Sekarang")
    print("  5. Hitung Skor Fitness")
    print("  6. Jalankan Seleksi Roulette")
    print("  7. Jalankan Crossover")
    print("  8. Jalankan Mutasi")
    print("  9. Simpan Jadi Generasi Baru")
    print("  10. Keluar")
    print("="*50)

def main():
    target_kata = ""
    ga = None

    cetak_menu_utama()
    while True:
        pilihan = input("\nPilih menu (1-10): ").strip()

        if pilihan == "1":
            print("\n" + "-"*40)
            print(" DAFTAR KAMUS BANJAR ".center(40, "-"))
            for k, v in kamus_daerah.items():
                print(f"  Kata Banjar: {k.ljust(10)} | Arti: {v}")
            print("-"*40)
        
        elif pilihan == "2":
            cari = input("\nMasukkan kata yang ingin dicari: ").upper().strip()
            if cari in kamus_daerah:
                print(f" [✓] Kata Ditemukan! Arti: '{kamus_daerah[cari]}'")
                print(f"     ➔ Kata '{cari}' dikunci sebagai target pencarian GA.")
                target_kata = cari
                ga = AlgoritmaGenetikaKamus(target_word=target_kata)
            else:
                print(" [X] Error: Kata tidak terdaftar di dalam database kamus.")
        
        elif pilihan == "3":
            if not target_kata or ga is None:
                print(" [!] Peringatan: Anda harus mengunci kata target di Menu 2 terlebih dahulu!")
                continue
            ga.input_populasi_manual()
            
        elif pilihan == "4":
            if ga and ga.populasi:
                ga.tampilkan_populasi()
            else:
                print(" [!] Peringatan: Data populasi kosong. Isi data di Menu 3 dahulu!")
            
        elif pilihan == "5":
            if ga and ga.populasi:
                ga.hitung_fitness()
            else:
                print(" [!] Peringatan: Populasi belum diisi. Jalankan Menu 3!")
            
        elif pilihan == "6":
            if ga and ga.fitness_scores:
                ga.seleksi_roulette()
            else:
                print(" [!] Peringatan: Hitung dahulu skor fitness di Menu 5!")
            
        elif pilihan == "7":
            if ga and ga.selected_parents:
                ga.crossover()
            else:
                print(" [!] Peringatan: Jalankan proses seleksi induk di Menu 6!")
            
        elif pilihan == "8":
            if ga and ga.offspring:
                ga.mutasi()
            else:
                print(" [!] Peringatan: Jalankan proses crossover di Menu 7!")
            
        elif pilihan == "9":
            if ga and ga.offspring:
                ga.buat_generasi_baru()
                ga.hitung_fitness()
            else:
                print(" [!] Peringatan: Jalankan proses mutasi di Menu 8!")
            
        elif pilihan == "10":
            print("\n >>> Program dihentikan. Terima kasih dan selamat menyusun laporan!")
            break
        else:
            print(" [!] Pilihan menu salah. Masukkan angka dari 1 sampai 10.")

if __name__ == "__main__":
    main()