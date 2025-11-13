import tkinter as tk
from tkinter import messagebox

# Membuat jendela utama
root = tk.Tk()
root.title("🧮 Kalkulator Unik & Menarik 💖")
root.geometry("350x500")
root.config(bg="#e4fce7")  # warna pink lembut

# Kotak tampilan hasil
entry = tk.Entry(root, font=("Consolas", 24), borderwidth=5, relief="ridge", justify="right", bg="#fff0f5")
entry.pack(pady=20, padx=10, fill="x")

# Fungsi tombol
def click(tombol):
    if tombol == "C":
        entry.delete(0, tk.END)
    elif tombol == "=":
        try:
            hasil = eval(entry.get())
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(hasil))
        except:
            messagebox.showerror("⚠️ Error", "Perhitungan tidak valid!")
    elif tombol == "😊":
        messagebox.showinfo("Hai!", "Kamu hebat hari ini 💕")
    else:
        entry.insert(tk.END, tombol)

# Tombol-tombol kalkulator
tombol_list = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "C", "+",
    "=", "😊"
]

# Frame untuk menampung tombol
frame = tk.Frame(root, bg="#e4fce7")
frame.pack()

# Warna tombol
warna_angka = "#c0f8bb"
warna_operasi = "#b4f48f"
warna_spesial = "#425044"

# Menampilkan tombol di layar
row_val = 0
col_val = 0

for tombol in tombol_list:
    if tombol == "=":
        warna = warna_spesial
    elif tombol in ["+", "-", "*", "/", "C"]:
        warna = warna_operasi
    else:
        warna = warna_angka

    btn = tk.Button(frame, text=tombol, width=6, height=2,
                    bg=warna, fg="black", font=("Arial", 14, "bold"),
                    command=lambda t=tombol: click(t))
    btn.grid(row=row_val, column=col_val, padx=5, pady=5)

    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

# Label footer lucu
footer = tk.Label(root, text="✨ Dibuat dengan Python untuk Pemula ✨", 
                  bg="#e6fce4", fg="#14ad28", font=("Arial", 10, "italic"))
footer.pack(pady=10)

root.mainloop()
