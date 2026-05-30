import requests
import time
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, Style, init

init(autoreset=True)

TARGET_URL = "http://127.0.0.1:5000/checkout"

def kirim_tembakan_cepat(thread_id):
    """Fungsi satu peluru request"""
    payload = {
        "buyer": f"AL_Bot_Clone_{thread_id}"  # Simulasi klon bot ke-1 sampai ke-10
    }
    
    start_time = time.time()
    try:
        response = requests.post(TARGET_URL, json=payload, timeout=3)
        latency = (time.time() - start_time) * 1000
        
        if response.status_code == 200:
            print(f"{Fore.GREEN}[SUCCESS] Thread-{thread_id} | Kecepatan: {latency:.2f} ms | {response.json().get('message')}")
        else:
            print(f"{Fore.RED}[OUT OF STOCK] Thread-{thread_id} | Kecepatan: {latency:.2f} ms | Server Menolak (Stok Habis)")
            
    except Exception as e:
        print(f"{Fore.YELLOW}[ERROR] Thread-{thread_id} | Gagal hit: {e}")

def eksekusi_massal(jumlah_akuns):
    print(f"{Fore.MAGENTA}==========================================")
    print(f"{Fore.MAGENTA}LAUNCHING MULTI-THREAD SNIPER MODE")
    print(f"{Fore.MAGENTA}Melepaskan {jumlah_akuns} Tembakan Bersamaan...")
    print(f"{Fore.MAGENTA}==========================================\n")
    
    # Membuka 10 jalur (threads) untuk nembak bareng dalam 1 milidetik
    with ThreadPoolExecutor(max_workers=jumlah_akuns) as executor:
        executor.map(kirim_tembakan_cepat, range(1, jumlah_akuns + 1))

if __name__ == "__main__":
    JUMLAH_TEMBAKAN = 12 # Kita kirim 12 request, padahal stok cuma 10. Biar kelihatan siapa yang menang dan kalah.
    eksekusi_massal(JUMLAH_TEMBAKAN)
