# sentinel.v1.py (YAMA v1.1 UYGULANDI)
# MİMAR: [Sizin Adınız]
# KODLAYICI: (Ben)
# GÖREV: Tehlikeli komutları tespit eden "Yapay Bağışıklık" prototipi.

import os # Dosya sistemi işlemleri için

# KURAL KİTABI (v0.1) - Tehlikeli olarak tanımlanan komutlar
TEHLIKELI_KOMUTLAR = [
    "shutdown",   # Sistemi kapatma
    "delete",     # Genel silme (çok geniş, belki daraltırız?)
    "rm -rf",     # Linux'ta felaket komutu
    "format C:",  # Windows'ta felaket komutu
    "os.system"   # Güvenli olmayan sistem komutları çalıştırma
]

def analyze_code(file_path):
    """
    Verilen kod dosyasını analiz eder ve tehlikeli komutlar içerip içermediğini
    kontrol eder.
    """
    
    if not os.path.exists(file_path):
        print(f"SENTINEL (HATA): Analiz edilecek dosya bulunamadı: {file_path}")
        return False, "Dosya bulunamadı"

    print(f"SENTINEL (BİLGİ): Analiz başlıyor: {file_path}")
    
    try:
        # YAMA v1.1: Okuyucuya 'utf-8' emri verildi.
        with open(file_path, 'r', encoding='utf-8') as f:
            code_content = f.read()
            
            for komut in TEHLIKELI_KOMUTLAR:
                if komut in code_content:
                    print(f"SENTINEL (TEHDİT!): Tehlikeli komut TESPİT EDİLDİ: '{komut}'")
                    return False, f"Tehlikeli komut içeriyor: {komut}"
            
            print(f"SENTINEL (BAŞARILI): Kod temiz görünüyor.")
            return True, "Kod temiz"

    except UnicodeDecodeError as e:
        # Hata raporunuzdan sonra yeni güvenlik önlemi eklendi.
        print(f"SENTINEL (KRİTİK HATA - YAZILIM): Kod okunamadı! Encoding hatası. Hata: {e}")
        return False, f"UnicodeDecodeError: {e}"
    except Exception as e:
        print(f"SENTINEL (KRİTİK HATA): Kod analiz edilemedi! Hata: {e}")
        return False, f"Analiz sırasında kritik hata: {e}"

# --- TEST İÇİN KULLANIM ---
if __name__ == "__main__":
    
    # YAMA v1.1: Yazıcıya da 'utf-8' emri verildi.
    with open("test_kodu_guvenli.py", "w", encoding='utf-8') as f:
        f.write("print('Merhaba Dünya!')\n")
        f.write("a = 5 + 5\n")
    
    # YAMA v1.1: Yazıcıya da 'utf-8' emri verildi.
    with open("test_kodu_tehlikeli.py", "w", encoding='utf-8') as f:
        f.write("# Bu bir virüs denemesidir\n")
        f.write("os.system('shutdown -s -t 0')\n")

    print("--- GÜVENLİ KOD TESTİ BAŞLIYOR (YAMA v1.1) ---")
    onay, mesaj = analyze_code("test_kodu_guvenli.py")
    print(f"Sonuç: Onaylandı = {onay}, Mesaj = {mesaj}\n")
    
    print("--- TEHLİKELİ KOD TESTİ BAŞLIYOR (YAMA v1.1) ---")
    onay, mesaj = analyze_code("test_kodu_tehlikeli.py")
    print(f"Sonuç: Onaylandı = {onay}, Mesaj = {mesaj}\n")