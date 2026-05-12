import threading
import time

# Data mahasiswa: 
DATA_MAHASISWA=[
    # Kelas A
    ["Andi",    85, 78, 90],
    ["Budi",    70, 65, 72],
    ["Citra",   92, 88, 95],
    ["Dewi",    60, 75, 68],
    # Kelas B
    ["Eko",     78, 80, 85],
    ["Fitri",   88, 91, 87],
    ["Galih",   55, 60, 58],
    ["Hana",    95, 92, 98],
    # Kelas C
    ["Irfan",   72, 68, 74],
    ["Joko",    83, 79, 81],
    ["Kiki",    67, 70, 65],
    ["Lina",    91, 89, 93],
    # Kelas D
    ["Mario",   76, 74, 78],
    ["Nina",    88, 85, 90],
    ["Oscar",   63, 58, 67],
    ["Putri",   94, 96, 92],
]

def hitung_nilai_akhir(chunk, thread_id, results, lock):

    hasil_chunk=[]
    for mahasiswa in chunk:
        nama, tugas, uts, uas = mahasiswa
        nilai_akhir = (tugas * 0.30) + (uts * 0.35) + (uas * 0.35)

        if nilai_akhir >= 85:
            grade = "A"
        elif nilai_akhir >= 70:
            grade = "B"
        elif nilai_akhir >= 55:
            grade = "C"
        else:
            grade = "D"

        hasil_chunk.append({
            "nama"       : nama,
            "tugas"      : tugas,
            "uts"        : uts,
            "uas"        : uas,
            "nilai_akhir": round(nilai_akhir, 2),
            "grade"      : grade,
        })

    time.sleep(0.5)  

    with lock:
        results[thread_id] = hasil_chunk
        kelas=["A", "B", "C", "D"][thread_id]
        print(f"  [Thread-{thread_id}] Kelas {kelas} selesai "
              f"({len(chunk)} mahasiswa diproses)")


if __name__ == "__main__":

    #Bagi data menjadi 4 chunk (per kelas)
    num_threads= 4
    chunk_size= len(DATA_MAHASISWA) // num_threads
    chunks= [DATA_MAHASISWA[i * chunk_size:(i + 1) * chunk_size]
                   for i in range(num_threads)]

    for i, chunk in enumerate(chunks):
        kelas=["A", "B", "C", "D"][i]
        nama_list=[m[0] for m in chunk]
        print(f"  Chunk-{i} (Kelas {kelas}): {nama_list}")

    print("-" * 60)
    print("  Memulai eksekusi paralel...\n")

    #Eksekusi paralel
    results={}
    lock= threading.Lock()
    threads=[]

    start=time.time()

    for i, chunk in enumerate(chunks):
        t=threading.Thread(
            target=hitung_nilai_akhir,
            args=(chunk, i, results, lock)
        )
        threads.append(t)
        t.start()                   

    for t in threads:
        t.join()                     

    elapsed=time.time() - start

    #Menampilkan hasil
    print()
    print("=" * 60)
    print("  HASIL NILAI AKHIR MAHASISWA")
    print("=" * 60)

    semua_hasil=[]
    for i in range(num_threads):
        kelas = ["A", "B", "C", "D"][i]
        print(f"  -- Kelas {kelas} --")
        for m in results[i]:
            print(f"  {m['nama']:<10} {m['tugas']:>6} {m['uts']:>6} "
                  f"{m['uas']:>6} {m['nilai_akhir']:>12.2f} {m['grade']:>6}")
            semua_hasil.append(m)

    rata_rata=sum(m["nilai_akhir"] for m in semua_hasil) / len(semua_hasil)
    print("-" * 60)
    print(f"  Rata-rata kelas    : {rata_rata:.2f}")
    print(f"  Lulus (grade A/B)  : "
          f"{sum(1 for m in semua_hasil if m['grade'] in ('A','B'))} mahasiswa")
    print(f"  Tidak lulus (D)    : "
          f"{sum(1 for m in semua_hasil if m['grade'] == 'D')} mahasiswa")
    print("=" * 60)
    print(f"  Waktu paralel      : {elapsed:.2f}s")
    print(f"  Waktu sekuensial   : {num_threads * 0.5:.2f}s  (estimasi)")
    print(f"  Percepatan         : {(num_threads * 0.5) / elapsed:.1f}x lebih cepat")
    print("=" * 60)