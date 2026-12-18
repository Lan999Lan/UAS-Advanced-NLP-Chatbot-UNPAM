# UAS-Advanced-NLP-Chatbot-UNPAM
Proyek UAS Advanced NLP: Pengembangan dan evaluasi chatbot layanan akademik Universitas Pamulang.

# Pengembangan dan Evaluasi Chatbot Layanan Akademik UNPAM Berbasis NLP

## 1. Deskripsi Proyek

Proyek ini merupakan tugas Ujian Akhir Semester (UAS) mata kuliah Advanced Natural Language Processing (NLP). Proyek berfokus pada pengembangan chatbot tanya-jawab untuk domain layanan akademik Universitas Pamulang (UNPAM).

Penelitian ini membandingkan beberapa pendekatan pemrosesan bahasa alami, yaitu model sequence-to-sequence, IndoGPT, serta Qwen2.5-1.5B-Instruct menggunakan pendekatan Zero-Shot dan fine-tuning QLoRA.

Model hasil fine-tuning QLoRA selanjutnya diintegrasikan ke dalam aplikasi chatbot berbasis Streamlit dengan bantuan Ollama.

## 2. Tujuan

1. Mengembangkan chatbot tanya-jawab untuk layanan akademik UNPAM.
2. Membandingkan performa beberapa arsitektur dan model bahasa.
3. Mengevaluasi kualitas jawaban menggunakan metrik otomatis dan penilaian manual.
4. Mengimplementasikan model hasil fine-tuning ke dalam aplikasi chatbot lokal.

## 3. Dataset

Dataset penelitian terdiri dari 500 pasangan pertanyaan dan jawaban (Question-Answer) dalam domain layanan akademik Universitas Pamulang.

Pembagian dataset dilakukan sebagai berikut:

| Subset | Jumlah | Proporsi |
|---|---:|---:|
| Training | 400 | 80% |
| Validation | 50 | 10% |
| Testing | 50 | 10% |
| **Total** | **500** | **100%** |

## 4. Model yang Digunakan

Model yang diuji dalam penelitian ini meliputi:

- RNN
- GRU
- GRU Attention
- IndoGPT
- Qwen2.5-1.5B-Instruct Zero-Shot
- Qwen2.5-1.5B-Instruct QLoRA

## 5. Metode Evaluasi

Evaluasi performa chatbot dilakukan menggunakan:

- Training Loss dan Validation Loss.
- ROUGE-L.
- BERTScore F1.
- Evaluasi manual berdasarkan kebenaran, kelancaran, dan relevansi jawaban.
- Waktu respons dan throughput inferensi.

## 6. Struktur Repository

| File/Folder | Keterangan |
|---|---|
| `app.py` | Kode utama aplikasi chatbot berbasis Streamlit. |
| `Modelfile` | Konfigurasi model untuk dijalankan menggunakan Ollama. |
| `requirements.txt` | Dependensi Python untuk menjalankan aplikasi chatbot. |
| `requirements-colab.txt` | Daftar dependensi untuk eksperimen dan pelatihan model di Google Colab. |
| `test_api_ollama.py` | Script pengujian komunikasi dengan API Ollama. |
| `UAS_Advanced_NLP_Wulan_Menjar.ipynb` | Notebook eksperimen pelatihan, fine-tuning, konversi, dan evaluasi model. |
| `Screenshot Halaman Chatbot.png` | Dokumentasi tampilan antarmuka chatbot. |

## 7. Teknologi yang Digunakan

- Python
- Streamlit
- PyTorch
- Hugging Face Transformers
- PEFT dan QLoRA
- Ollama
- Google Colab

## 8. Instalasi dan Menjalankan Aplikasi

### A. Persiapan

Pastikan Python dan Ollama sudah terinstal pada komputer.

### B. Clone Repository

```bash
git clone https://github.com/Lan999Lan/UAS-Advanced-NLP-Chatbot-UNPAM.git
```

Ganti `Lan999Lan` dengan username GitHub pemilik repository.

### C. Masuk ke Folder Proyek

```bash
cd UAS-Advanced-NLP-Chatbot-UNPAM
```

### D. Instal Dependensi Aplikasi

```bash
pip install -r requirements.txt
```

### E. Persiapkan Model Ollama

File model GGUF tidak disertakan dalam repository. Siapkan file GGUF yang kompatibel dengan konfigurasi `Modelfile`, kemudian jalankan:

```bash
ollama create asisten-uas -f Modelfile
```

### F. Jalankan Aplikasi

```bash
streamlit run app.py
```

## 9. Eksperimen di Google Colab

Notebook eksperimen dapat dibuka menggunakan Google Colab. Untuk menyiapkan dependensi eksperimen, jalankan:

```bash
pip install -r requirements-colab.txt
```

Proses konversi model menggunakan llama.cpp memerlukan instalasi dan konfigurasi tambahan sebagaimana dijelaskan dalam notebook.

## 10. Dokumentasi Aplikasi

Screenshot antarmuka chatbot tersedia dalam repository ini sebagai dokumentasi hasil implementasi aplikasi.

## 11. Catatan

- Dataset penelitian tidak disertakan dalam repository.
- File model GGUF tidak disertakan karena ukuran filenya besar.
- Adapter hasil fine-tuning QLoRA belum disertakan dalam repository.
- Untuk menjalankan aplikasi, pengguna perlu menyediakan model GGUF yang sesuai dengan konfigurasi Ollama.
- Daftar dependensi merupakan dokumentasi lingkungan aplikasi dan eksperimen, sehingga kebutuhan instalasi dapat berbeda bergantung pada lingkungan yang digunakan.

Repository ini disusun sebagai dokumentasi kode program, proses eksperimen, dan hasil pengembangan chatbot untuk keperluan akademik.

