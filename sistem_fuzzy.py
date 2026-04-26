# tugas responsi kb
# fuzzy tingkat stres mahasiswa

import tkinter as tk
from tkinter import messagebox

# rumus segitiga
def segitiga(x, a, b, c):
    if x <= a or x >= c:
        return 0.0
    elif x <= b:
        return (x - a) / (b - a) if b != a else 1.0
    else:
        return (c - x) / (c - b) if c != b else 1.0

# set variabel fuzzy

# jam tidur per hari
def tidur_kurang(x): return segitiga(x, 0, 0, 5)
def tidur_cukup(x): return segitiga(x, 3, 6, 9)
def tidur_lebih(x): return segitiga(x, 7, 12, 12)

# tugas per minggu
def tugas_sedikit(x): return segitiga(x, 0, 0, 5)
def tugas_sedang(x): return segitiga(x, 3, 7, 11)
def tugas_banyak(x): return segitiga(x, 9, 15, 15)

# jam main sosmed
def sosmed_jarang(x): return segitiga(x, 0, 0, 3)
def sosmed_sedang(x): return segitiga(x, 2, 5, 8)
def sosmed_sering(x): return segitiga(x, 6, 10, 10)

# output stres
def stres_rendah(x): return segitiga(x, 0, 0, 40)
def stres_sedang(x): return segitiga(x, 25, 50, 75)
def stres_tinggi(x): return segitiga(x, 60, 100, 100)

# rule fuzzynya
# urutan: tidur, tugas, sosmed, hasil
aturan = [
    # kl kurang tidur
    ("kurang", "banyak", "sering", "tinggi"),
    ("kurang", "banyak", "sedang", "tinggi"),
    ("kurang", "banyak", "jarang", "tinggi"),
    ("kurang", "sedang", "sering", "tinggi"),
    ("kurang", "sedang", "sedang", "sedang"),
    ("kurang", "sedang", "jarang", "sedang"),
    ("kurang", "sedikit", "sering", "sedang"),
    ("kurang", "sedikit", "sedang", "sedang"),
    ("kurang", "sedikit", "jarang", "rendah"),

    # kl tidur cukup
    ("cukup", "banyak", "sering", "tinggi"),
    ("cukup", "banyak", "sedang", "sedang"),
    ("cukup", "banyak", "jarang", "sedang"),
    ("cukup", "sedang", "sering", "sedang"),
    ("cukup", "sedang", "sedang", "sedang"),
    ("cukup", "sedang", "jarang", "rendah"),
    ("cukup", "sedikit", "sering", "sedang"),
    ("cukup", "sedikit", "sedang", "rendah"),
    ("cukup", "sedikit", "jarang", "rendah"),

    # kl kebanyakan tidur
    ("lebih", "banyak", "sering", "sedang"),
    ("lebih", "banyak", "sedang", "sedang"),
    ("lebih", "banyak", "jarang", "sedang"),
    ("lebih", "sedang", "sering", "sedang"),
    ("lebih", "sedang", "sedang", "rendah"),
    ("lebih", "sedang", "jarang", "rendah"),
    ("lebih", "sedikit", "sering", "rendah"),
    ("lebih", "sedikit", "sedang", "rendah"),
    ("lebih", "sedikit", "jarang", "rendah"),
]

# nyari nilai derajat keanggotaan
def get_membership_tidur(x):
    return {
        "kurang": tidur_kurang(x),
        "cukup": tidur_cukup(x),
        "lebih": tidur_lebih(x)
    }

def get_membership_tugas(x):
    return {
        "sedikit": tugas_sedikit(x),
        "sedang": tugas_sedang(x),
        "banyak": tugas_banyak(x)
    }

def get_membership_sosmed(x):
    return {
        "jarang": sosmed_jarang(x),
        "sedang": sosmed_sedang(x),
        "sering": sosmed_sering(x)
    }

def get_output_mf(label, x):
    if label == "rendah":
        return stres_rendah(x)
    elif label == "sedang":
        return stres_sedang(x)
    else:
        return stres_tinggi(x)

# hitung mamdani sama centroid
def hitung_stres(jam_tidur, beban_tugas, jam_sosmed):
    mt = get_membership_tidur(jam_tidur)
    mb = get_membership_tugas(beban_tugas)
    ms = get_membership_sosmed(jam_sosmed)

    # evaluasi rules
    kekuatan_output = {"rendah": 0, "sedang": 0, "tinggi": 0}

    for t, b, s, out in aturan:
        alpha = min(mt[t], mb[b], ms[s])
        if alpha > kekuatan_output[out]:
            kekuatan_output[out] = alpha

    # hitung centroid
    step = 0.5
    pembilang = 0
    penyebut = 0
    x = 0
    while x <= 100:
        # gabungin semua area
        agg = 0
        for label, kekuatan in kekuatan_output.items():
            val = min(get_output_mf(label, x), kekuatan)
            if val > agg:
                agg = val
        pembilang += x * agg
        penyebut += agg
        x += step

    if penyebut == 0:
        return 50.0, kekuatan_output, mt, mb, ms

    hasil = pembilang / penyebut
    return round(hasil, 1), kekuatan_output, mt, mb, ms


# bikin tampilan ui pake tkinter

class AplikasiStres:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Fuzzy - Tingkat Stres Mahasiswa")
        self.root.geometry("750x620")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        # tulisan judul
        judul = tk.Label(root, text="Sistem Fuzzy - Tingkat Stres Mahasiswa",
                         font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333")
        judul.pack(pady=(15, 5))

        sub = tk.Label(root, text="Metode Mamdani | Defuzzifikasi Centroid",
                       font=("Arial", 9), bg="#f0f0f0", fg="#777")
        sub.pack()

        # kotak input
        frame_input = tk.LabelFrame(root, text=" Input Parameter ",
                                    font=("Arial", 10, "bold"),
                                    bg="#f0f0f0", fg="#444",
                                    padx=15, pady=10)
        frame_input.pack(fill="x", padx=20, pady=(15, 5))

        # Jam Tidur
        tk.Label(frame_input, text="Jam Tidur per Hari (0-12):",
                 bg="#f0f0f0", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        self.slider_tidur = tk.Scale(frame_input, from_=0, to=12,
                                     orient="horizontal", length=350,
                                     resolution=0.5, bg="#f0f0f0",
                                     highlightthickness=0)
        self.slider_tidur.set(6)
        self.slider_tidur.grid(row=0, column=1, padx=10, pady=5)

        # Beban Tugas
        tk.Label(frame_input, text="Jumlah Tugas per Minggu (0-15):",
                 bg="#f0f0f0", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
        self.slider_tugas = tk.Scale(frame_input, from_=0, to=15,
                                     orient="horizontal", length=350,
                                     resolution=1, bg="#f0f0f0",
                                     highlightthickness=0)
        self.slider_tugas.set(5)
        self.slider_tugas.grid(row=1, column=1, padx=10, pady=5)

        # Jam Sosmed
        tk.Label(frame_input, text="Jam Sosial Media per Hari (0-10):",
                 bg="#f0f0f0", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
        self.slider_sosmed = tk.Scale(frame_input, from_=0, to=10,
                                      orient="horizontal", length=350,
                                      resolution=0.5, bg="#f0f0f0",
                                      highlightthickness=0)
        self.slider_sosmed.set(3)
        self.slider_sosmed.grid(row=2, column=1, padx=10, pady=5)

        # tombol
        btn = tk.Button(root, text="Hitung Tingkat Stres",
                        command=self.proses, font=("Arial", 11, "bold"),
                        bg="#4a7abc", fg="white", padx=20, pady=8,
                        activebackground="#3a6aac", cursor="hand2", bd=0)
        btn.pack(pady=12)

        # tempat hasil
        self.frame_hasil = tk.LabelFrame(root, text=" Hasil Analisis ",
                                         font=("Arial", 10, "bold"),
                                         bg="#f0f0f0", fg="#444",
                                         padx=15, pady=10)
        self.frame_hasil.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        # teks default
        self.label_placeholder = tk.Label(self.frame_hasil,
                                          text="Atur parameter di atas lalu klik 'Hitung Tingkat Stres'",
                                          bg="#f0f0f0", fg="#999",
                                          font=("Arial", 10))
        self.label_placeholder.pack(expand=True)

    def proses(self):
        jam_tidur = self.slider_tidur.get()
        beban_tugas = self.slider_tugas.get()
        jam_sosmed = self.slider_sosmed.get()

        hasil, output, mt, mb, ms = hitung_stres(jam_tidur, beban_tugas, jam_sosmed)

        # nentuin label stresnya
        if hasil >= 65:
            kategori = "TINGGI"
            warna = "#d9534f"
        elif hasil >= 35:
            kategori = "SEDANG"
            warna = "#f0ad4e"
        else:
            kategori = "RENDAH"
            warna = "#5cb85c"

        # clear dlu
        for w in self.frame_hasil.winfo_children():
            w.destroy()

        # print nilai
        tk.Label(self.frame_hasil, text=f"Skor Stres: {hasil}",
                 font=("Arial", 20, "bold"), bg="#f0f0f0",
                 fg=warna).pack(pady=(5, 2))

        tk.Label(self.frame_hasil, text=f"Kategori: {kategori}",
                 font=("Arial", 13, "bold"), bg="#f0f0f0",
                 fg=warna).pack()

        # bar detailnya
        detail_frame = tk.Frame(self.frame_hasil, bg="#f0f0f0")
        detail_frame.pack(fill="x", pady=(10, 0))

        # yg kiri
        kiri = tk.Frame(detail_frame, bg="#f0f0f0")
        kiri.pack(side="left", fill="both", expand=True, padx=(0, 10))

        tk.Label(kiri, text="Derajat Keanggotaan Input:",
                 font=("Arial", 9, "bold"), bg="#f0f0f0",
                 fg="#555", anchor="w").pack(fill="x")

        for nama, data in [("Jam Tidur", mt), ("Beban Tugas", mb), ("Jam Sosmed", ms)]:
            tk.Label(kiri, text=f"  {nama}:", font=("Arial", 9, "bold"),
                     bg="#f0f0f0", fg="#666", anchor="w").pack(fill="x", pady=(4, 0))
            for k, v in data.items():
                bar_frame = tk.Frame(kiri, bg="#f0f0f0")
                bar_frame.pack(fill="x", padx=(15, 5))
                tk.Label(bar_frame, text=f"{k}: {v:.3f}",
                         font=("Arial", 8), bg="#f0f0f0", fg="#777",
                         width=20, anchor="w").pack(side="left")
                canvas = tk.Canvas(bar_frame, width=120, height=10,
                                   bg="#ddd", highlightthickness=0)
                canvas.pack(side="left")
                canvas.create_rectangle(0, 0, int(v * 120), 10, fill="#4a7abc", outline="")

        # yg kanan
        kanan = tk.Frame(detail_frame, bg="#f0f0f0")
        kanan.pack(side="right", fill="both", expand=True, padx=(10, 0))

        tk.Label(kanan, text="Kekuatan Output:",
                 font=("Arial", 9, "bold"), bg="#f0f0f0",
                 fg="#555", anchor="w").pack(fill="x")

        warna_out = {"rendah": "#5cb85c", "sedang": "#f0ad4e", "tinggi": "#d9534f"}
        for k, v in output.items():
            bar_frame = tk.Frame(kanan, bg="#f0f0f0")
            bar_frame.pack(fill="x", padx=5, pady=2)
            tk.Label(bar_frame, text=f"{k.capitalize()}: {v:.3f}",
                     font=("Arial", 9), bg="#f0f0f0", fg="#666",
                     width=18, anchor="w").pack(side="left")
            canvas = tk.Canvas(bar_frame, width=140, height=14,
                               bg="#ddd", highlightthickness=0)
            canvas.pack(side="left")
            canvas.create_rectangle(0, 0, int(v * 140), 14,
                                    fill=warna_out.get(k, "#999"), outline="")

        # kasih saran dikit
        tk.Label(kanan, text="\nKeterangan:",
                 font=("Arial", 9, "bold"), bg="#f0f0f0",
                 fg="#555", anchor="w").pack(fill="x")

        tips = {
            "RENDAH": "Stres Anda masih terkendali.\nPertahankan pola hidup sehat!",
            "SEDANG": "Stres mulai meningkat.\nCoba atur waktu istirahat lebih baik.",
            "TINGGI": "Stres Anda cukup tinggi!\nKurangi beban dan istirahat yang cukup."
        }
        tk.Label(kanan, text=tips[kategori],
                 font=("Arial", 9), bg="#f0f0f0", fg="#666",
                 anchor="w", justify="left").pack(fill="x", pady=5)


# run
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiStres(root)
    root.mainloop()
