# bootloader.py (NİHAİ ANA BEYİN v13.1 - "GENETİK KUSUR" DÜZELTMESİ)
# MİMAR: [Sizin Adınız]
# KODLAYICI (Ben)
# GÖREV: Ajan'ın "Nihai Yükleyicisi".
# YAMA v13.1: Kodlayıcı'nın (benim) v13.0'da UNUTTUĞU
#             'load_config()' fonksiyonuna 'encoding="utf-8"'
#             parametresi eklendi. Bu, 'charmap' (v13.0)
#             çökmesini (UnicodeDecodeError) düzeltir.

import os
import sys
import subprocess
import karantina # v11.0 Karantinamızı (Beyin Test Cihazı) import eder
import shutil
import time
import json # v13.0: 'config.json' (v13.0) okumak için

# --- v13.0 YAŞAM DESTEĞİ (config.json) ---
CONFIG_FILE = "config.json"

# --- v11.0 MİMARİ SABİTLERİ ---
ACTIVE_BRAIN_FILE = "active_brain.py"
PROPOSED_BRAIN_FILE = "proposed_brain_upgrade.py"
BRAIN_ARCHIVE_DIR = "brain_archive" 

def load_config():
    """
    (YENİ v13.0) 'config.json' (v13.0) dosyasını okur ve
    aktif 'Provider' (Gemini/OpenAI) ile 'API Anahtarı'nı (v13.0) döndürür.
    (YAMA v13.1) 'encoding="utf-8"' eklendi.
    """
    print(f"BOOTLOADER (BİLGİ): 'Yaşam Desteği' ({CONFIG_FILE}) okunuyor...")
    try:
        # === YAMA v13.1 BURADA ===
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = json.load(f)
        # ========================
        
        provider = config["ACTIVE_BRAIN_PROVIDER"]
        api_key = config["API_KEYS"].get(provider)
        
        if not api_key or (not api_key.startswith("sk-") and not api_key.startswith("AIzaSy")):
             # (Basit bir kontrol, anahtarın 'boş' olmadığını ve
             #  bilinen bir formatta başladığını varsayar)
             raise ValueError(f"'{provider}' için 'config.json' (v13.0) dosyasında API anahtarı bulunamadı veya geçersiz.")
             
        print(f"BOOTLOADER (BİLGİ): Aktif 'Zeka' (AI) Sağlayıcısı: {provider}")
        return provider, api_key

    except FileNotFoundError:
        print(f"BOOTLOADER (KRİTİK HATA): 'Yaşam Desteği' ({CONFIG_FILE}) bulunamadı!")
        print("Lütfen 'config.json' (v13.0) dosyasını 'v13.0' talimatlarına göre oluşturun.")
        sys.exit()
    except Exception as e:
        print(f"BOOTLOADER (KRİTİK HATA): 'config.json' (v13.0) dosyası okunamadı! Hata: {e}")
        sys.exit()


def run_bootloader(provider, api_key):
    """(v11.0) Beyin Yükseltme ve Çalıştırma Döngüsü"""
    
    print("--- BOOTLOADER (v13.1) BAŞLATILIYOR ---")
    
    # 0. Arşiv klasörü var mı kontrol et
    if not os.path.exists(BRAIN_ARCHIVE_DIR):
        os.makedirs(BRAIN_ARCHIVE_DIR)

    # 1. YENİ BİR BEYİN YÜKSELTMESİ (META-PROGRAMLAMA) TESPİT EDİLDİ Mİ?
    if os.path.exists(PROPOSED_BRAIN_FILE):
        print(f"BOOTLOADER (BİLGİ): Yeni beyin yükseltmesi ({PROPOSED_BRAIN_FILE}) bulundu.")
        print("BOOTLOADER (BİLGİ): 'Ajan İntiharı'nı (Agent Suicide) önlemek için 'Karantina' (v11.0) testi başlatılıyor...")
        
        is_safe = karantina.test_new_brain(PROPOSED_BRAIN_FILE)
        
        if is_safe:
            # 3. TEST BAŞARILI (EVRİM)
            print("BOOTLOADER (BAŞARILI): Yeni beyin testi geçti. Beyin yükseltiliyor...")
            
            try:
                # Eski beyni (v13.0) arşive kaldır
                archive_name = f"active_brain_v{int(time.time())}.py"
                archive_path = os.path.join(BRAIN_ARCHIVE_DIR, archive_name)
                
                if os.path.exists(ACTIVE_BRAIN_FILE):
                    shutil.move(ACTIVE_BRAIN_FILE, archive_path)
                    print(f"BOOTLOADER (BİLGİ): Eski beyin '{archive_path}' olarak arşivlendi.")
                else:
                    print("BOOTLOADER (BİLGİ): Arşivlenecek 'active_brain.py' (v13.0) bulunamadı.")

                # Yeni beyni (v14.0?) 'aktif' yap
                shutil.move(PROPOSED_BRAIN_FILE, ACTIVE_BRAIN_FILE)
                
                print(f"BOOTLOADER (BİLGİ): YENİ BEYİN '{ACTIVE_BRAIN_FILE}' (v14.0?) AKTİF.")
                
            except Exception as e:
                print(f"BOOTLOADER (KRİTİK HATA): Beyin yükseltme hatası! Hata: {e}")
                print("BOOTLOADER (BİLGİ): Güvenli moda (eski beyin) dönülüyor...")
        
        else:
            # 4. TEST BAŞARISIZ (AJAN İNTİHARI ÖNLENDİ)
            print(f"BOOTLOADER (BAŞARISIZ): Yeni beyin ({PROPOSED_BRAIN_FILE}) 'Karantina' (v11.0) testini geçemedi.")
            print(f"BOOTLOADER (BİLGİ): 'Ajan İntiharı' (Agent Suicide) önlendi.")
            os.remove(PROPOSED_BRAIN_FILE)
            print(f"BOOTLOADER (BİLGİ): Hatalı beyin ('{PROPOSED_BRAIN_FILE}') silindi.")
            print("BOOTLOADER (BİLGİ): Güvenli (eski) beyin ile devam ediliyor...")

    else:
        # 1. Yükseltme yok, normal başlatma
        print("BOOTLOADER (BİLGİ): Yükseltilecek yeni beyin bulunamadı.")
        
    # 5. GÜVENLİ (AKTİF) BEYNİ ÇALIŞTIR (YAŞAM DESTEĞİ İLE)
    if not os.path.exists(ACTIVE_BRAIN_FILE):
        print(f"BOOTLOADER (KRİTİK HATA): '{ACTIVE_BRAIN_FILE}' bulunamadı! Ajan (AI) başlatılamıyor!")
        print("Lütfen 'active_brain.py' (v13.0) kodunu manuel olarak oluşturun.")
        sys.exit()
        
    print(f"BOOTLOADER (BİLGİ): '{ACTIVE_BRAIN_FILE}' (Güvenli Beyin) başlatılıyor...")
    print(f"BOOTLOADER (BİLGİ): 'Yaşam Desteği' (v13.1: {provider} / {api_key[:4]}...) beyne enjekte ediliyor...")
    print("--- BOOTLOADER (v13.1) GÖREVİNİ TAMAMLADI. KONTROL 'AJAN'A (AI) GEÇİYOR ---")
    
    try:
        # (YENİ v13.0) 'Ajan'ı (AI) ('active_brain.py' (v13.0)) çalıştır
        # VE 'PROVIDER'ı (Gemini/OpenAI) (v13.0) 'argv[1]' olarak,
        # VE API anahtarını 'argv[2]' olarak enjekte et
        subprocess.run([sys.executable, ACTIVE_BRAIN_FILE, provider, api_key])
        
    except KeyboardInterrupt:
        print("\nBOOTLOADER (BİLGİ): 'Ctrl+C' algılandı. Ajan (AI) sunucusu durduruluyor.")
    except Exception as e:
        print(f"BOOTLOADER (KRİTİK HATA): 'Ajan Beyni' ('{ACTIVE_BRAIN_FILE}') çalışırken çöktü! Hata: {e}")

# --- SİSTEMİ ÇALIŞTIR ---
if __name__ == "__main__":
    # 1. "Yaşam Desteği"ni (v13.1) yükle
    provider, api_key = load_config()
    
    # 2. "Yükleyici"yi (v13.1) o "Yaşam Desteği" (v13.1) ile çalıştır
    run_bootloader(provider, api_key)
