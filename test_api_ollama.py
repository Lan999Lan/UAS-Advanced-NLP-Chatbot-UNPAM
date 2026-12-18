import requests
import time

def ask(q, model="asisten-uas"):
    start_time = time.time()

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": q,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    data = response.json()

    elapsed = time.time() - start_time

    token_count = data.get("eval_count", 0)
    duration = data.get("eval_duration", 0)

    tps = token_count / (duration / 1e9) if duration else 0

    return data["response"], elapsed, tps


if __name__ == "__main__":
    pertanyaan = "Apa saja layanan akademik yang tersedia di Universitas Pamulang?"

    jawaban, waktu, kecepatan = ask(pertanyaan)

    print("PERTANYAAN:")
    print(pertanyaan)

    print("\nJAWABAN CHATBOT:")
    print(jawaban)

    print(f"\nWaktu respons: {waktu:.2f} detik")
    print(f"Kecepatan generasi: {kecepatan:.2f} token/detik")