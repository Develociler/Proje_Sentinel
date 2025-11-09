# mimar_konsolu.py (MİMAR ARAYÜZÜ v8.0)
# MİMAR: [Sizin Adınız]
# KODLAYICI: (Ben)
# GÖREV: Ayrı bir CMD penceresinden çalıştırılır.
#        'ajan_sunucusu.py' (Beyin) ile konuşmanızı sağlar.

import socket

# Ajan Sunucusunun adresi (ajan_sunucusu.py'deki ile AYNI olmalı)
SERVER_HOST = '127.0.0.1'
SERVER_PORT = 12345

def run_console():
    print("--- MİMAR KONSOLU (v8.0) ---")
    print("Ajan Sunucusuna ('ajan_sunucusu.py') bağlanılıyor...")
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((SERVER_HOST, SERVER_PORT))
            print(f"BAŞARILI: Ajan'a ({SERVER_HOST}:{SERVER_PORT}) bağlandı.")
            print("Emirlerinizi bekliyor... (Çıkmak için 'çıkış' yazın)")
            
            while True:
                # 1. Mimar'dan (sizden) emir al
                message = input("\nMimar Emri (örn: 'Türkiye'deki haberleri ara') > ")
                
                if message.lower() == 'çıkış':
                    print("Bağlantı kesiliyor...")
                    break
                
                if not message:
                    continue

                # 2. Emri Ajan'a (Sunucuya) gönder
                s.sendall(message.encode('utf-8'))
                
                # 3. Ajan'ın cevabını bekle
                print("AJAN DÜŞÜNÜYOR... (Cevap bekleniyor...)")
                response = s.recv(4096) # 4KB'a kadar cevap al
                
                # 4. Cevabı ekrana yazdır
                print(f"\n{response.decode('utf-8')}")
                
    except ConnectionRefusedError:
        print("\nBAĞLANTI HATASI: Ajan Sunucusuna bağlanılamadı.")
        print("Lütfen önce 'ajan_sunucusu.py' dosyasını (CMD Penceresi 1) çalıştırdığınızdan emin olun.")
    except Exception as e:
        print(f"\nBİR HATA OLDU: {e}")

if __name__ == "__main__":
    run_console()