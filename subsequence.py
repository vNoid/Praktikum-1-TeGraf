import random
import tkinter as tk

def bisa_dilanjutkan(a, b, naik_ketat):
    if naik_ketat:
        return a < b
    return a <= b

def cari_subsequence(angka, naik_ketat=True, batas=500):
    n = len(angka)
    panjang = [1] * n

    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if bisa_dilanjutkan(angka[i], angka[j], naik_ketat):
                panjang[i] = max(panjang[i], 1 + panjang[j])

    panjang_maks = max(panjang, default=0)
    daftar_hasil = set()

    def dfs(i, jalur):
        if len(daftar_hasil) >= batas + 1:
            return

        jalur = jalur + [angka[i]]

        if len(jalur) == panjang_maks:
            daftar_hasil.add(tuple(jalur))
            return

        for j in range(i + 1, n):
            if (bisa_dilanjutkan(angka[i], angka[j], naik_ketat)
                    and panjang[j] == panjang[i] - 1):
                dfs(j, jalur)

    for i in range(n):
        if panjang[i] == panjang_maks:
            dfs(i, [])

    lebih_banyak = len(daftar_hasil) > batas
    hasil = sorted(daftar_hasil)[:batas]

    return panjang_maks, hasil, lebih_banyak

def buat_pohon(angka, naik_ketat):
    def cari_anak(mulai, induk):
        cabang = []

        for j in range(mulai, len(angka)):
            if induk is None or bisa_dilanjutkan(induk, angka[j], naik_ketat):
                cabang.append(
                    (angka[j], cari_anak(j + 1, angka[j]))
                )

        return cabang

    return (None, cari_anak(0, None))

def gambar_pohon(angka, naik_ketat):
    canvas.delete("all")
    posisi_daun = [30]

    def gambar(node, level):
        nilai, cabang = node
        y = 30 + level * 75

        if cabang:
            posisi_anak = [gambar(c, level + 1) for c in cabang]
            x = (posisi_anak[0] + posisi_anak[-1]) / 2

            for px in posisi_anak:
                canvas.create_line(x, y + 15, px, y + 60)
        else:
            x = posisi_daun[0]
            posisi_daun[0] += 38

        canvas.create_oval(
            x - 15, y - 15, x + 15, y + 15,
            fill="white"
        )

        if nilai is not None:
            canvas.create_text(x, y, text=str(nilai))

        return x

    gambar(buat_pohon(angka, naik_ketat), 0)
    canvas.config(scrollregion=canvas.bbox("all"))

def jalankan_pencarian():
    canvas.delete("all")

    try:
        angka = [
            int(x) for x in entri.get().replace(",", " ").split()
        ]
    except ValueError:
        info.set("Masukkan bilangan bulat yang dipisahkan dengan koma atau spasi.")
        return

    if not angka:
        info.set("Silakan masukkan minimal satu bilangan.")
        return

    panjang_maks, hasil, lebih_banyak = cari_subsequence(
        angka, naik_ketat.get()
    )

    teks = (
        f"Panjang subsequence terpanjang: {panjang_maks}"
        f"   |   Hasil ditampilkan: {len(hasil)}"
    )

    if lebih_banyak:
        teks += "\nJumlah hasil melebihi 500. Hanya 500 hasil yang ditampilkan."

    teks += "\n" + "\n".join(
        ", ".join(map(str, h)) for h in hasil[:8]
    )

    if len(hasil) > 8:
        teks += f"\n... dan {len(hasil) - 8} hasil lainnya"

    info.set(teks)

    if len(angka) <= 12:
        gambar_pohon(angka, naik_ketat.get())
    else:
        canvas.create_text(
            20, 20,
            anchor="nw",
            text="Pohon hanya ditampilkan untuk input maksimal 12 bilangan."
        )
        canvas.config(scrollregion=canvas.bbox("all"))

def isi_angka_acak():
    entri.delete(0, "end")
    angka = random.sample(range(30), 9)
    entri.insert(0, ", ".join(map(str, angka)))
    jalankan_pencarian()

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Largest Monotonically Increasing Subsequence")
    root.geometry("1100x650")

    bagian_atas = tk.Frame(root, padx=10, pady=10)
    bagian_atas.pack(fill="x")

    tk.Label(bagian_atas, text="Masukkan bilangan:").pack(side="left")

    entri = tk.Entry(bagian_atas, width=42)
    entri.insert(0, "4, 1, 13, 7, 0, 2, 8, 11, 3")
    entri.pack(side="left", padx=6)

    naik_ketat = tk.BooleanVar(value=True)

    tk.Checkbutton(
        bagian_atas,
        text="Kenaikan harus ketat",
        variable=naik_ketat,
        command=jalankan_pencarian
    ).pack(side="left")

    tk.Button(
        bagian_atas,
        text="Cari subsequence",
        command=jalankan_pencarian
    ).pack(side="left", padx=6)

    tk.Button(
        bagian_atas,
        text="Angka acak",
        command=isi_angka_acak
    ).pack(side="left")

    entri.bind("<Return>", lambda e: jalankan_pencarian())

    info = tk.StringVar()

    tk.Label(
        root,
        textvariable=info,
        justify="left",
        anchor="w",
        padx=10
    ).pack(fill="x")

    bingkai = tk.Frame(root)
    bingkai.pack(fill="both", expand=True, padx=10, pady=10)

    canvas = tk.Canvas(bingkai, bg="#fdf3d8")

    scrollbar_x = tk.Scrollbar(
        bingkai, orient="horizontal", command=canvas.xview
    )
    scrollbar_y = tk.Scrollbar(
        bingkai, orient="vertical", command=canvas.yview
    )

    canvas.config(
        xscrollcommand=scrollbar_x.set,
        yscrollcommand=scrollbar_y.set
    )

    scrollbar_x.pack(side="bottom", fill="x")
    scrollbar_y.pack(side="right", fill="y")
    canvas.pack(fill="both", expand=True)

    jalankan_pencarian()

    root.mainloop()