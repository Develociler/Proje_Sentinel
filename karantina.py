# karantina.py (YÜKSELTME v11.0 - "BEYİN TEST CİHAZI")
# MİMAR: [Sizin Adınız]
# KODLAYICI (Ben)
# GÖREV: Karantina prototipi.
# YAMA v11.0: "Ajan İntiharı"nı (Agent Suicide) önlemek için,
#            artık sadece 'run_in_quarantine' (beceri testi) değil,
#            'test_new_brain' (YENİ BEYİN TESTİ) fonksiyonunu da içerir.
#            Bu yeni fonksiyon, 'bootloader.py' (v13.0) tarafından,
#            Ajan'ın (AI) yeni icat ettiği beyinlerin (örn: proposed_brain_upgrade.py)
#            güvenli olup olmadığını test etmek için kullanılır.
# YAMA v11.2 (DÜZELTME): v11.0'daki 'kopyalama' (copy-paste) hatası
#                       (SyntaxError: expected 'except' or 'finally' block)
#                       düzeltildi.

import subprocess
import sys
import os
import time
import socket # YENİ (v11.0): Yeni Beyin'in 'ayrı CMD' (socket)
            #               fonksiyonunun çalışıp çalışmadığını test etmek için.

KARANTINA_SURE_LIMITI = 10  # Beceri testi limiti
BRAIN_BOOT_TIMEOUT = 15   # Beyin testi limiti (Başlaması için 15sn)

# --- v8.1 (GÜNCEL) "BECERİ TESTİ" ---
# (Bu, 'active_brain.py' (v13.0) tarafından beceri icat etmek için kullanılır)
def run_in_quarantine(file_path):
    """
    (v8.1) Verilen Python *becerisini* güvenli bir karantina ortamında çalıştırır.
    (Hâlâ 'skill_library' klasörünü 'env' olarak ekler.)
    """
    print(f"\nKARANTİNA (BİLGİ) (v8.1): Beceri testi için alınıyor: {file_path}")
    
    env = os.environ.copy()
    skill_lib_path = os.path.abspath("skill_library")
    existing_path = env.get('PYTHONPATH', '')
    env['PYTHONPATH'] = f"{skill_lib_path}{os.pathsep}{existing_path}"
    
    print(f"KARANTİNA (BİLGİ) (v8.1): 'skill_library' adresi ({skill_lib_path}) test ortamına eklendi.")

    try:
        result = subprocess.run(
            [sys.executable, file_path],
            capture_output=True, 
            timeout=KARANTINA_SURE_LIMITI,
            env=env
        )
        stdout_log = result.stdout.decode('utf-8', errors='ignore')
        stderr_log = result.stderr.decode('utf-8', errors='ignore')
        
        if result.returncode == 0:
            print("KARANTİNA (BAŞARILI): Beceri hatasız çalıştı.")
            return True, stdout_log
        else:
            print("KARANTİNA (BAŞARISIZ): Beceri çalışırken çöktü!")
            return False, stderr_log

    except subprocess.TimeoutExpired:
        print(f"KARANTİNA (BAŞARISIZ): Beceri {KARANTINA_SURE_LIMITI} saniye limitini aştı!")
        return False, "TimeoutExpired: Beceri limiti aştı."
    except Exception as e:
        print(f"KARANTİNA (KRİTİK HATA): Beceri test sistemi çöktü! Hata: {e}")
        return False, f"Karantina hatası: {e}"

# --- v11.0 (YENİ) "BEYİN TESTİ" ---
# (Bu, SADECE 'bootloader.py' (v13.0) tarafından Ajan'ın (AI) kendi beynini
#  yükseltmesinden önce kullanılır)
def test_new_brain(brain_file_path):
    """
    (YENİ v11.0) Verilen Python *beynini* (örn: proposed_brain_v11.py)
    tam bir sistem testi olarak çalıştırır.
    'Ajan İntiharı'nı (Agent Suicide) önler.
    """
    print(f"\n--- KARANTİNA (BEYİN TESTİ v11.0) BAŞLATILIYOR ---")
    print(f"KARANTİNA (BİLGİ): Yükseltilmek istenen yeni beyin '{brain_file_path}' test edilecek...")
    
    # 1. 'skill_library' adres defterini (v8.1) ayarla
    env = os.environ.copy()
    skill_lib_path = os.path.abspath("skill_library")
    existing_path = env.get('PYTHONPATH', '')
    env['PYTHONPATH'] = f"{skill_lib_path}{os.pathsep}{existing_path}"
    
    process = None
    try:
        # 2. BEYNİ ÇALIŞTIR (Popen, 'run' değil, çünkü bu bir 'sunucu')
        print("KARANTİNA (BİLGİ): Yeni Beyin (v11.0) 'subprocess.Popen' ile başlatılıyor...")
        
        # (v13.0 DÜZELTMESİ: 'active_brain.py' (v13.0) 'Provider' (Gemini/OpenAI) (v13.0)
        #  ve 'API_KEY' (v13.0) argümanları bekler.
        #  'Karantina' (v13.0) 'sahte' (dummy) argümanlar sağlamalıdır,
        #  aksi takdirde 'active_brain.py' (v13.0) 'sys.argv' (v13.0) hatasıyla çöker.)
        process_args = [
            sys.executable, 
            brain_file_path,
            "TEST_MODE_GOOGLE_GEMINI", # Sahte Provider (argv[1])
            "TEST_MODE_DUMMY_KEY"      # Sahte API Anahtarı (argv[2])
        ]
        
        process = subprocess.Popen(
            process_args,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding='utf-8',
            errors='ignore'
        )
        
        # 3. BEYNİN "UYANMASINI" BEKLE
        print(f"KARANTİNA (BİLGİ): Beynin 'socket' (ayrı CMD) açması için {BRAIN_BOOT_TIMEOUT}sn bekleniyor...")
        
        try:
            stdout_data, stderr_data = process.communicate(timeout=BRAIN_BOOT_TIMEOUT)
            
            if process.returncode != 0:
                print(f"KARANTİNA (BAŞARISIZ!): Yeni Beyin başlarken çöktü (returncode: {process.returncode}).")
                print(f"KARANTİNA (HATA RAPORU):\n{stderr_data}")
                return False # Ajan İntiharı ÖNLENDİ
            else:
                print(f"KARANTİNA (BAŞARISIZ!): Yeni Beyin bir 'sunucu' değil. Başladı ve bitti.")
                return False # Ajan İntiharı ÖNLENDİ

        except subprocess.TimeoutExpired:
            print("KARANTİNA (BİLGİ): Beyin 'TimeoutExpired' verdi (Başarılı: Hâlâ çalışıyor).")
            pass 
            
        # 4. BEYNİN "AYRI CMD" (Socket) TESTİ
        print("KARANTİNA (BİLGİ): Beynin 'ayrı CMD' (socket 12345) portu test ediliyor...")
        try:
            # (v13.0 Notu: 'config.json' (v13.0) dosyasını okumuyoruz,
            #  çünkü 'bootloader.py' (v13.0) ve 'active_brain.py' (v13.0)
            #  dosyalarının AYNI portu (12345) kullandığını biliyoruz.)
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(5) 
                s.connect(('127.0.0.1', 12345)) # Port 12345
            print("KARANTİNA (BİLGİ): 'Ayrı CMD' portu (12345) BAŞARIYLA bağlandı.")
        except Exception as e:
            print(f"KARANTİNA (BAŞARISIZ!): Yeni Beyin çalışıyor AMA 'ayrı CMD' (socket) açamadı! Hata: {e}")
            return False # Ajan İntiharı ÖNLENDİ

        # 5. TÜM TESTLER BAŞARILI
        print(f"\n>>> KARANTİNA (BAŞARILI!): Yeni Beyin (v11.0) tüm testleri geçti. <<<")
        print("KARANTİNA (BİLGİ): 'Bootloader' (v13.0) bu beyni 'aktif' olarak ayarlayabilir.")
        return True

    except Exception as e:
        print(f"KARANTİNA (KRİTİK HATA): 'Beyin Test Cihazı' (v11.0) çöktü! Hata: {e}")
        return False
    finally:
        # Test bittiğinde, 'Beyin'i (hâlâ çalışıyorsa) öldür
        if process and process.poll() is None:
            print("KARANTİNA (BİLGİ): Test beyni kapatılıyor...")
            process.terminate()
            process.wait()

# --- TEST İÇİN KULLANIM ---
if __name__ == "__main__":
    
    print("--- KARANTİNA SİSTEMİ (v11.0/v13.0) KENDİNİ TEST EDİYOR ---")
    
    # 1. 'skill_library'nin var olduğundan emin ol
    if not os.path.exists("skill_library"):
        os.makedirs("skill_library")
    
    # 2. 'skill_library' içine sahte bir 'test_becerisi' koy
    with open(os.path.join("skill_library", "sahte_beceri.py"), "w", encoding='utf-8') as f:
        f.write("def calis():\n")
        f.write("    return 'SAHTE BECERİ (v8.1) BAŞARIYLA IMPORT EDİLDİ!'\n")

    # 3. Bu 'sahte_beceri'yi 'import' etmeyi deneyen bir test kodu yaz
    with open("test_kodu_import_v8.1.py", "w", encoding='utf-8') as f:
        f.write("import sahte_beceri\n")
        f.write("print(sahte_beceri.calis())\n")

    print("\n--- IMPORT TESTİ (v8.1) BAŞLIYOR (ModuleNotFoundError'ı test ediyor) ---")
    onay, log = run_in_quarantine("test_kodu_import_v8.1.py")
    print(f"Sonuç: Onaylandı = {onay}\nLog:\n{log}")
    
    if onay and "BAŞARIYLA IMPORT EDİLDİ" in log:
        print("\n>>> KARANTİNA (v8.1) BECERİ TESTİ BAŞARILI: 'import' hatası çözüldü. <<<")
    else:
        print("\n>>> KARANTİNA (v8.1) BECERİ TESTİ BAŞARISIZ! 'import' hatası devam ediyor. <<<")
