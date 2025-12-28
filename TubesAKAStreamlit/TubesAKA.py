import streamlit as st
import time
import matplotlib.pyplot as plt

# FUNGSI CEK BILANGAN PRIMA
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


# ITERATIF: PRIMA TERBESAR
def largest_prime_iterative(n):
    for i in range(n, 1, -1):
        if is_prime(i):
            return i
    return None


# REKURSIF: PRIMA TERBESAR
def largest_prime_recursive(n):
    if n < 2:
        return None
    if is_prime(n):
        return n
    return largest_prime_recursive(n - 1)


# STREAMLIT UI
st.set_page_config(page_title="Analisis Bilangan Prima", layout="wide")

st.title("🔢 Analisis Kompleksitas Algoritma Pencarian Bilangan Prima Terbesar")
st.write(
    """
    **Studi Kasus Perbandingan Implementasi Iteratif dan Rekursif**  
    Aplikasi ini membandingkan performa dua pendekatan algoritma
    dalam mencari **bilangan prima terbesar ≤ n**.
    """
)

# INPUT USER
input_numbers = st.text_input(
    "Masukkan beberapa bilangan (pisahkan dengan koma)",
    value="10,50,100,500"
)

if st.button("🔍 Proses Analisis"):
    try:
        numbers = [int(x.strip()) for x in input_numbers.split(",")]

        iter_times = []
        rec_times = []
        iter_results = []
        rec_results = []

        for n in numbers:
            # Iteratif
            start = time.perf_counter()
            iter_prime = largest_prime_iterative(n)
            end = time.perf_counter()
            iter_time = (end - start) * 1000

            # Rekursif
            start = time.perf_counter()
            rec_prime = largest_prime_recursive(n)
            end = time.perf_counter()
            rec_time = (end - start) * 1000

            iter_times.append(iter_time)
            rec_times.append(rec_time)
            iter_results.append(iter_prime)
            rec_results.append(rec_prime)

        # TABEL HASIL
        st.subheader("📊 Tabel Hasil Analisis")
        st.table({
            "Bilangan n": numbers,
            "Prima Terbesar (Iteratif)": iter_results,
            "Waktu Iteratif (ms)": [round(t, 4) for t in iter_times],
            "Prima Terbesar (Rekursif)": rec_results,
            "Waktu Rekursif (ms)": [round(t, 4) for t in rec_times],
        })

        # GRAFIK
        st.subheader("📈 Grafik Perbandingan Running Time")

        fig, ax = plt.subplots()
        ax.plot(numbers, iter_times, marker="o", label="Iteratif")
        ax.plot(numbers, rec_times, marker="o", label="Rekursif")

        ax.set_xlabel("Nilai n")
        ax.set_ylabel("Waktu Eksekusi (ms)")
        ax.set_title("Perbandingan Waktu Eksekusi Algoritma")
        ax.legend()
        ax.grid(True)

        st.pyplot(fig)

        # KESIMPULAN
        avg_iter = sum(iter_times) / len(iter_times)
        avg_rec = sum(rec_times) / len(rec_times)

        st.subheader("🧠 Kesimpulan")
        st.write(f"- Rata-rata waktu **Iteratif**: **{avg_iter:.4f} ms**")
        st.write(f"- Rata-rata waktu **Rekursif**: **{avg_rec:.4f} ms**")

        if avg_iter < avg_rec:
            st.success("✅ Algoritma **Iteratif lebih efisien** untuk studi kasus ini.")
        else:
            st.success("✅ Algoritma **Rekursif lebih efisien** untuk studi kasus ini.")

    except ValueError:
        st.error("❌ Pastikan input hanya berisi angka dan koma.")
