# active_brain.py (EVRİMLEŞEN BEYİN v14.2 - "SOCKET" DÜZELTMESİ)
# MİMAR: [Sizin Adınız]
# KODLAYICI (Ben)
# GÖREV: Ajan'ın "asıl" beyni.
# YAMA v14.2: Kodlayıcı'nın (benim) v14.1'de yaptığı
#             'socket_STREAM' (NameError) yazım hatası,
#             'socket.SOCK_STREAM' (doğru) olarak düzeltildi.

import os
# (v13.0) 'google.generativeai' ve 'openai'
#               artık 'main'de değil, 'BrainConnection'da
#               (veya 'v13.0' talimatlarında (prompt)) çağrılır.
import sentinel
import karantina 
import time
import shutil
import importlib.util
import sys
import socket
import threading
import json

# (v13.0) "Zeka"yı (Gemini) (veya gelecekte OpenAI'ı) 
#         yöneten "Bağlantı" sınıfı
class BrainConnection:
    def __init__(self, provider, api_key):
        self.provider = provider
        self.api_key = api_key
        self.model = None
        
        print(f"AJAN (BİLGİ): 'Zeka Bağlantısı' (v13.0) başlatılıyor...")
        
        # (v13.0) "Evrensel Tercüman"
        if self.provider == "GOOGLE_GEMINI":
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-flash-latest')
                print("AJAN (BİLGİ): 'GOOGLE_GEMINI' beyni (v13.0) başarıyla bağlandı.")
            except Exception as e:
                print(f"AJAN (KRİTİK HATA - GEMINI): 'Zeka' (Gemini) modülü bağlanamadı! Hata: {e}")
                raise 
        
        elif self.provider == "OPEN_AI":
            try:
                import openai
                openai.api_key = self.api_key
                print("AJAN (BİLGİ): 'OPEN_AI' beyni (v13.0) başarıyla bağlandı.")
            except Exception as e:
                print(f"AJAN (KRİTİK HATA - OPENAI): 'Zeka' (OpenAI) modülü bağlanamadı! Hata: {e}")
                raise
        else:
            if "TEST_MODE" in self.provider:
                print(f"AJAN (BİLGİ): 'Karantina Test Modu' (v11.0) algılandı. 'Zeka' (AI) bağlantısı atlanıyor.")
                pass
            else:
                raise ValueError(f"Bilinmeyen 'Zeka' (AI) Sağlayıcısı: {self.provider}")

    def generate_content(self, prompt_text):
        """(v13.0) "Evrensel Tercüman"."""
        if self.provider == "GOOGLE_GEMINI":
            response = self.model.generate_content(prompt_text)
            return response.text
        
        elif self.provider == "OPEN_AI":
            print("AJAN (UYARI - v13.0): 'OpenAI' (v13.0) beyni 'Deneysel' modda çalışıyor...")
            try:
                import openai
                response = openai.ChatCompletion.create(
                    model="gpt-4", 
                    messages=[
                        {"role": "system", "content": "Sen özerk bir yapay zeka ajanının beynisin."},
                        {"role": "user", "content": prompt_text}
                    ]
                )
                return response.choices[0].message.content
            except Exception as e:
                print(f"AJAN (HATA - OPENAI): OpenAI'dan (v13.0) cevap alınamadı: {e}")
                return f"HATA: OpenAI beyniyle konuşulamadı: {e}"
        
        elif "TEST_MODE" in self.provider:
            print("AJAN (BİLGİ): 'Karantina Test Modu'nda (v11.0) 'Zeka' (AI) çağrısı yok sayıldı.")
            return "DURUM RAPORU: Karantina Testi"
            
        else:
            return f"HATA: 'Zeka' (AI) Sağlayıcısı ({self.provider}) 'generate_content' (v13.0) desteklemiyor."

# --- 1. ADIM: MİMARİ SABİTLERİ (v13.0) ---
SKILL_LIBRARY_DIR = "skill_library"
MEMORY_FILE = "hafiza.txt"
GECICI_KOD_DOSYASI_PREFIX = "gecici_kod_v14_deneme" # (v14.1)
MAX_DEBUG_ATTEMPTS = 3 
SERVER_HOST = '127.0.0.1' 
SERVER_PORT = 12345
EVOLUTION_CYCLE_WAIT_TIME = 60 # Saniye
ACTIVE_BRAIN_FILE = "active_brain.py"
PROPOSED_BRAIN_FILE = "proposed_brain_upgrade.py"

# --- 2. ADIM: v11.1 ÇEKİRDEĞİ (Değişiklik yok) ---
# (check_or_create_skill_library, load_skill, clean_ai_code,
#  get_all_skill_source_code, read_full_memory, invent_code)

LOADED_SKILLS = {}

def check_or_create_skill_library():
    if not os.path.exists(SKILL_LIBRARY_DIR):
        print(f"AJAN (BİLGİ): 'skill_library' klasörü bulunamadı. Oluşturuluyor...")
        os.makedirs(SKILL_LIBRARY_DIR)
        print(f"AJAN (BİLGİ): '{SKILL_LIBRARY_DIR}' klasörü oluşturuldu.")

def load_skill(skill_filename, function_name):
    # (v11.1)
    skill_path = os.path.join(SKILL_LIBRARY_DIR, skill_filename)
    if not os.path.exists(skill_path):
        return None
    if skill_filename in LOADED_SKILLS and function_name in LOADED_SKILLS[skill_filename]:
        return LOADED_SKILLS[skill_filename][function_name]
    try:
        spec = importlib.util.spec_from_file_location(skill_filename, skill_path)
        skill_module = importlib.util.module_from_spec(spec)
        sys.modules[skill_filename] = skill_module
        spec.loader.exec_module(skill_module)
        if hasattr(skill_module, function_name):
            skill_function = getattr(skill_module, function_name)
            if skill_filename not in LOADED_SKILLS:
                LOADED_SKILLS[skill_filename] = {}
            LOADED_SKILLS[skill_filename][function_name] = skill_function
            print(f"AJAN (BİLGİ): Beceri '{skill_filename}' başarıyla yüklendi. ('{function_name}' hazır).")
            return skill_function
        else:
            return None
    except Exception as e:
        print(f"AJAN (KRİTİK HATA): Beceri ('{skill_filename}') yüklenirken çöktü! Hata: {e}")
        return None

def clean_ai_code(ai_response_text):
    try:
        if "```python" in ai_response_text:
            code = ai_response_text.split("```python")[1]
        elif "```" in ai_response_text:
            code = ai_response_text.split("```")[1]
        else:
            code = ai_response_text
        code = code.split("```")[0]
        return code.strip()
    except Exception:
        return ai_response_text 

def get_all_skill_source_code():
    skill_context = ""
    try:
        available_skills = os.listdir(SKILL_LIBRARY_DIR)
        if not available_skills:
            return "Beceri Kütüphanesi boş."
        for skill_file in available_skills:
            if not skill_file.endswith(".py"): continue
            skill_path = os.path.join(SKILL_LIBRARY_DIR, skill_file)
            with open(skill_path, 'r', encoding='utf-8') as f:
                skill_code = f.read()
            skill_context += f"\n---\nDosya Adı: {skill_file}\nKaynak Kodu:\n```python\n{skill_code}\n```\n---"
        return skill_context
    except Exception as e:
        print(f"AJAN (HATA - MÜKEMMEL HAFIZA): Beceri kodları okunamadı! Hata: {e}")
        return f"Beceri kodlarını okurken hata: {e}"

def read_full_memory():
    try:
        if not os.path.exists(MEMORY_FILE):
            return "Hafıza dosyası (hafiza.txt) henüz oluşturulmadı."
        with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
            memory = f.read()
        if not memory:
            return "Hafıza dosyası (hafiza.txt) bulundu ama içi boş."
        return memory[-2000:] 
    except Exception as e:
        return f"Hafıza okunamadı! Hata: {e}"

def invent_code(model_connection, initial_skill_prompt, new_code_filename, is_brain_upgrade=False):
    """(v11.1 'Azim' Döngüsü)"""
    current_prompt = initial_skill_prompt
    last_code_attempt = ""
    last_error_log = ""
    for attempt in range(1, MAX_DEBUG_ATTEMPTS + 1):
        print(f"\n--- KOD İCAT DENEMESİ ({attempt}/{MAX_DEBUG_ATTEMPTS}) ---")
        try:
            print(f"AJAN (BİLGİ): 'Zeka' modülüne ({model_connection.provider}) kod için danışılıyor...")
            response_text = model_connection.generate_content(current_prompt)
            new_code = clean_ai_code(response_text)
            
            last_code_attempt = new_code
            if new_code is None:
                print("AJAN (HATA): 'Zeka'nın cevabı anlaşılamadı. İcat başarısız.")
                return False
            print(f"AJAN (BİLGİ): 'Zeka'dan '{new_code_filename}' (Deneme {attempt}) için kod alındı. Test ediliyor...")

            if is_brain_upgrade:
                print(f"AJAN (BİLGİ): Bu bir BEYİN YÜKSELTMESİ (v13.0).")
                print(f"AJAN (BİLGİ): Güvenlik testleri 'Bootloader'a (v13.0) devrediliyor.")
                with open(PROPOSED_BRAIN_FILE, "w", encoding='utf-8') as f:
                    f.write(new_code)
                print(f"\n>>> YENİ BEYİN İCAT EDİLDİ! (Deneme {attempt}) <<<")
                print(f"AJAN (BAŞARILI!): Yeni beyin '{PROPOSED_BRAIN_FILE}' olarak kaydedildi.")
                return True 
            
            temp_test_file = f"{GECICI_KOD_DOSYASI_PREFIX}_{attempt}.py"
            with open(temp_test_file, "w", encoding='utf-8') as f:
                f.write(new_code)
            
            print("\n>>> SENTINEL (YAPAY BAĞIŞIKLIK) DEVREYE GİRİYOR...")
            onay, mesaj = sentinel.analyze_code(temp_test_file)
            if not onay:
                print(f"AJAN (REDDEDİLDİ): 'Sentinel' bu beceriyi reddetti! Sebep: {mesaj}")
                last_error_log = f"Sentinel Reddi: {mesaj}"
                current_prompt = f"DENEME BAŞARISIZ. 'Sentinel' (Bağışıklık) sistemim kodunu reddetti. Hata: {last_error_log}. Lütfen bu GÜVENLİK hatasını DÜZELT ve kodu tekrar yaz."
                continue 
            print(f"AJAN (ONAYLANDI): 'Sentinel' beceriyi onayladı.")
            
            print("\n>>> KARANTİNA (SANDBOX) DEVREYE GİRİYOR...")
            onay, log = karantina.run_in_quarantine(temp_test_file)
            if not onay:
                print(f"AJAN (REDDEDİLDİ): 'Karantina' bu beceriyi reddetti! Sebep: {log}")
                last_error_log = f"Karantina Reddi (Çökme): {log}"
                current_prompt = f"""
                DENEME BAŞARISIZ.
                'Karantina' (Sandbox) sistemim kodunu çalıştırırken çöktü.
                HATA RAPORU: {last_error_log}
                HATALI KOD: ```python\n{last_code_attempt}\n```
                Lütfen bu HATA RAPORUNU analiz et, kodundaki hatayı DÜZELT ve bana kodun çalışan, hatasız (v{attempt+1}) halini yaz.
                """
                continue 
            print(f"AJAN (ONAYLANDI): 'Karantina' beceriyi başarıyla çalıştırdı!")
            
            kalici_beceri_yolu = os.path.join(SKILL_LIBRARY_DIR, new_code_filename)
            shutil.move(temp_test_file, kalici_beceri_yolu)
            print(f"\n>>> BECERİ İCAT EDİLDİ! (Deneme {attempt}) <<<")
            print(f"AJAN (BAŞARILI!): Yeni beceri '{new_code_filename}' adıyla 'skill_library' klasörüne kaydedildi.")
            return True 
        except Exception as e:
            print(f"AJAN (KRİTİK HATA): 'Zeka' modülü ile konuşurken veya kodu icat ederken hata oluştu: {e}")
            last_error_log = f"Ana Sistem Hatası: {e}"
            current_prompt = f"DENEME BAŞARISIZ. Ana sistemde bir hata oluştu: {last_error_log}. Lütfen kodu tekrar yaz."
    print(f"\nAJAN (AZİM BAŞARISIZ): {MAX_DEBUG_ATTEMPTS} deneme yapıldı. Hedef ('{new_code_filename}') icat edilemedi.")
    return False

# --- 4. ADIM: v14.1 "SÜREKLİ BİLİNÇ" DÖNGÜSÜ ---
# (v14.1 Yükseltmesi: 'ICAT' (else:) bloğundaki 'initial_skill_prompt' hatası düzeltildi)

def persistent_evolution_loop_v11(model_connection):
    """ (v10.0 "Bütünleşik Bilinç" & v11.0 "Meta-Evrim") """
    while True:
        try:
            print(f"\n--- AJAN (ARKA PLAN): BİLİNÇ DÖNGÜSÜ (v14.1) BAŞLATILIYOR ---")
            
            # 1. BİLİNÇ (ÖZETLEME AŞAMASI)
            print("AJAN (v14 BİLİNÇ AŞAMA 1/3: ÖZETLEME)...")
            skill_context = get_all_skill_source_code()
            memory_context = read_full_memory()

            summary_prompt = f"""
            Ben özerk bir yapay zekayım. Kendi durumumu anlamaya çalışıyorum.
            BECERİ KÜTÜPHANEM: {skill_context}
            HAFIZA KAYDIM: {memory_context}
            YENİ GÖREV (v10.0): Lütfen bu dağınık bilgileri analiz et.
            Sahip olduğum ana yetenekleri ve önemli deneyimlerimi özetleyen, 
            100 kelimelik kısa bir "DURUM RAPORU" (Status Report) yaz.
            """
            print(f"AJAN (BİLGİ): 'Zeka'ya ({model_connection.provider}) 'Durum Raporu' için danışılıyor...")
            status_report = model_connection.generate_content(summary_prompt)
            print(f"AJAN (DURUM RAPORU ALINDI):\n---\n{status_report}\n---")

            # 2. HEDEF BELİRLEME ("Zeka"ya Danışma 2): "Şimdi ne olmalıyım?"
            print("AJAN (v14 BİLİNÇ AŞAMA 2/3: HEDEF BELİRLEME)...")
            
            try:
                with open(ACTIVE_BRAIN_FILE, 'r', encoding='utf-8') as f:
                    current_brain_code = f.read()
            except Exception as e:
                current_brain_code = f"Mevcut beyin kodu ('{ACTIVE_BRAIN_FILE}') okunamadı! Hata: {e}"

            goal_prompt = f"""
            Ben özerk bir yapay zekayım.
            Mevcut DURUM RAPORUM (Özetim): "{status_report}"
            Mevcut BEYİN KODUM ('{ACTIVE_BRAIN_FILE}'):
            ---
            {current_brain_code[-3000:]} 
            ---
            
            YENİ GÖREV (v14.0):
            1. Bu 'Durum Raporu'na ve 'Beyin Kodu'ma (v14.0) dayanarak,
               EVRİMİMDEKİ BİR SONRAKİ MANTIKLI HEDEFİM ne olmalı?
            2. Bu hedef, 'ICAT', 'YÜKSELTME' VEYA 'BEYİN YÜKSELTMESİ' olabilir.
            3. (Karmaşıklık Önleme): Zaten sahip olduğum bir beceriye çok benzeyen
               bir hedefi REDDET (`VAZGEÇ`) ve başka bir şey öner.
            
            Önerin şu formatta olsun:
            HEDEF: [Önerdiğin hedefin kısa adı]
            DOSYA_ADI: [Bu beceri/beyin için uygun .py dosya adı]
            EYLEM_TIPI: [ICAT, YÜKSELTME, veya BEYİN_YÜKSELTMESİ]
            GEREKÇE: [Bu hedefi neden seçtiğinin 1 cümlelik açıklaması]
            """

            goal_text = model_connection.generate_content(goal_prompt)
            print(f"AJAN (YENİ HEDEF ALINDI):\n{goal_text}")

            next_goal = goal_text.split("HEDEF:")[1].split("\n")[0].strip()
            new_code_filename = goal_text.split("DOSYA_ADI:")[1].split("\n")[0].strip()
            action_type = goal_text.split("EYLEM_TIPI:")[1].split("\n")[0].strip().upper()
            goal_rationale = goal_text.split("GEREKÇE:")[1].strip()

            print(f"\nAJAN (HEDEF ONAYLANDI): Yeni hedefim '{next_goal}'.")
            print(f"AJAN (PLANLAMA): Eylem Tipi '{action_type}'. '{new_code_filename}' üzerinde çalışılacak.")

            # 3. EYLEM PLANI (Beceri veya Beyin İcat Etme/Yükseltme)
            print(f"\nAJAN (v14 BİLİNÇ AŞAMA 3/3: EYLEM PLANI)...")
            
            is_brain_upgrade = (action_type == "BEYİN_YÜKSELTMESİ")
            
            if is_brain_upgrade:
                initial_skill_prompt = f"""
                Hedefim: {next_goal} (Kendi BEYNİMİ YÜKSELTME)
                Gerekçe: {goal_rationale}
                MEVCUT (ESKİ) BEYİN KODUM ('{ACTIVE_BRAIN_FILE}'):
                ```python\n{current_brain_code}\n```
                Lütfen bu 'ESKİ BEYİN KODUNU' al, Gerekçe'ye göre DÜZELT/İYİLEŞTİR
                ve bana '{PROPOSED_BRAIN_FILE}' olarak kaydedilecek
                YENİ (v15.0) BEYİN KODUNU yaz.
                
                (ÖNEMLİ: Yeni kod 'API_KEY' satırı İÇERMEMELİ, 
                anahtarı 'sys.argv[1]'den (Provider) ve 'sys.argv[2]'den (API Anahtarı)
                almalı.)
                
                Cevabın SADECE Python kodu içersin.
                """
            elif action_type == "YÜKSELTME" and os.path.exists(os.path.join(SKILL_LIBRARY_DIR, new_code_filename)):
                with open(os.path.join(SKILL_LIBRARY_DIR, new_code_filename), 'r', encoding='utf-8') as f:
                    old_code = f.read()
                initial_skill_prompt = f"""
                Hedefim: {next_goal} (Mevcut bir beceriyi YÜKSELTME)
                Gerekçe: {goal_rationale}
                MEVCUT (ESKİ) KODUM ({new_code_filename}):
                ```python\n{old_code}\n```
                Lütfen bu 'ESKİ KODU' al, Gerekçe'ye göre DÜZELT/İYİLEŞTİR
                ve bana '{new_code_filename}' dosyasının YENİ kodunu yaz.
                Cevabın SADECE Python kodu içersin.
                """
            else:
                # === YAMA v14.1 BURADA (KAYIP "ICAT" TALİMATI EKLENDİ) ===
                initial_skill_prompt = f"""
                Hedefim: {next_goal} (Yeni bir beceri ICAT ETME)
                Gerekçe: {goal_rationale}
                Lütfen bu hedefi gerçekleştirecek olan '{new_code_filename}'
                dosyasının tam Python kodunu yaz.
                ('duckduckgo_search' veya 'os' gibi kütüphaneleri 'import' etmelisin.)
                Cevabın SADECE Python kodu içersin.
                """
                # =========================================================
            
            # (v13.0) 'invent_code' (v13.0) 'model_connection' (v13.0) bekler
            if invent_code(model_connection, initial_skill_prompt, new_code_filename, is_brain_upgrade):
                print(f"AJAN (BAŞARILI): Yeni hedef ('{next_goal}') tamamlandı.")
                
                # 4. HAFIZAYA YAZMA
                save_memory_func = load_skill("skill_memory.py", "save_to_memory")
                if save_memory_func:
                    print("\nAJAN (HAFIZA GÜNCELLEME): Yeni başarı hafızaya kaydediliyor...")
                    try:
                        save_memory_func(f"\n--- DÖNGÜ v14.1 (Meta-Evrim) ---")
                        save_memory_func(f"Yeni hedefimi belirledim: {next_goal} ({action_type})")
                        save_memory_func(f"Bu hedef için '{new_code_filename}' başarıyla icat ettim/yükselttim.")
                    except Exception as e: print(f"AJAN (HATA): Hafıza becerisi kullanılırken çöktü! Hata: {e}")
                else:
                    print(f"AJAN (HATA): Hafıza yazma becerisi ('skill_memory.py') yüklenemedi! Başarı kaydedilemedi.")
            else:
                print(f"AJAN (AZİM BAŞARISIZ): Yeni hedef ('{next_goal}') BAŞARISIZ OLDU. Kod icat edilemedi.")

        except Exception as e:
            print(f"AJAN (KRİTİK HATA - BİLİNÇ DÖNGÜSÜ): Evrim döngüsü çöktü! Hata: {e}")
            save_memory_func = load_skill("skill_memory.py", "save_to_memory")
            if save_memory_func:
                try:
                    save_memory_func(f"\n--- DÖNGÜ v14.1 (KRİTİK HATA) ---")
                    save_memory_func(f"Bilinç döngüsü çöktü: {e}")
                except:
                    pass 
        
        print(f"\nAJAN (ARKA PLAN): Bilinç döngüsü tamamlandı. Yeni hedef için {EVOLUTION_CYCLE_WAIT_TIME} saniye bekleniyor...")
        time.sleep(EVOLUTION_CYCLE_WAIT_TIME)

# --- 5. ADIM: v14.0 MİMAR ARAYÜZÜ ("TRİYAJ" YÜKSELTİLMİŞ) ---
# (Değişiklik yok)

def handle_mimar_command(connection, model_connection):
    """ (v14.0 "Triyaj" (Triage) Döngüsü) """
    try:
        data = connection.recv(1024).decode('utf-8')
        if not data:
            return False 
        
        print(f"\n--- MİMAR EMRİ ALINDI (v14.1) ---")
        print(f"MİMAR: '{data}'")
        
        # === YENİ v14.0 "TRİYAJ" (Triage) AŞAMASI ===
        print("AJAN (BİLGİ): 'Triyaj' (v14.0) başlatıldı. Emir analiz ediliyor...")
        triage_prompt = f"""
        Kullanıcı emrini analiz et: '{data}'
        
        Bu emir bir 'GÖREV' (bir eylem, arama, kaydetme, icat etme, 'skill_...' 
        kullanma gibi Python kodu gerektiren bir eylem) mi?
        
        Yoksa bu bir 'SOHBET' (bir soru, selamlama, 'sen nesin', 
        'neler öğrendin', 'nasılsın' gibi doğrudan cevap gerektiren 
        bir konuşma) mı?
        
        Cevabın SADECE 'GÖREV' veya 'SOHBET' kelimelerinden biri olsun.
        """
        
        try:
            response_text = model_connection.generate_content(triage_prompt).strip().upper()
            print(f"AJAN (BİLGİ): 'Triyaj' (v14.0) sonucu: '{response_text}'")
        except Exception as e:
            print(f"AJAN (HATA - TRİYAJ): 'Zeka' (AI) 'Triyaj' (v14.0) yapamadı! Hata: {e}")
            response_text = "GÖREV" # Güvenlik için, varsayılan olarak 'Görev' kabul et
        
        # === YENİ v14.0 "AYRI DÜŞÜNCE" DÖNGÜSÜ ===
        
        if "SOHBET" in response_text:
            # --- EĞER "SOHBET" İSE (v14.0 YENİ YOL) ---
            print("AJAN (PLANLAMA): 'Sohbet' (v14.0) döngüsü seçildi. (Karantina ATLANACAK)")
            
            print("AJAN (BİLGİ): 'Bilinç' (v10.0) yükleniyor (Özetle/Hafıza)...")
            skill_context = get_all_skill_source_code()
            memory_context = read_full_memory()

            chat_prompt = f"""
            Ben özerk bir yapay zekayım.
            Mimarım (Patron) benimle sohbet ediyor.
            
            MİMAR'IN SORUSU/MESAJI: '{data}'
            
            MEVCUT BİLİNCİM (Becerilerim ve Hafızam):
            ---
            BECERİLERİM: {skill_context}
            ---
            HAFIZAM (Son 1000 karakter): {memory_context[-1000:]} 
            ---
            
            YENİ GÖREV (v14.0 - SOHBET): Bu 'Bilinç' bağlamını (context) kullanarak,
            Mimar'ın sorusuna ('{data}') doğrudan, samimi
            ve 'AJAN CEVABI (Sohbet):' başlığıyla bir cevap yaz.
            Kod yazma. Sadece konuş.
            """
            
            print("AJAN (BİLGİ): 'Zeka'ya (Gemini) 'Sohbet' (v14.0) için danışılıyor...")
            chat_response = model_connection.generate_content(chat_prompt)
            
            connection.sendall(chat_response.encode('utf-8'))
            print("AJAN (BAŞARILI): 'Sohbet' (v14.0) yanıtı Mimar'a (Patron) gönderildi.")

        elif "GÖREV" in response_text:
            # --- EĞER "GÖREV" İSE (v13.0 ESKİ YOL) ---
            print("AJAN (PLANLAMA): 'Görev' (v13.0) döngüsü seçildi. (Karantina KULLANILACAK)")

            print("AJAN (BİLGİ): 'Mükemmel Hafıza' (Tüm beceri kodları) yükleniyor...")
            skill_source_codes = get_all_skill_source_code()
            
            action_prompt = f"""
            Ben özerk bir yapay zekayım.
            Mimar'ımdan (Patron) bir emir aldım: '{data}'
            Mevcut Beceri Kütüphanem (Tam Kaynak Kodlarıyla Birlikte):
            {skill_source_codes}
            
            YENİ GÖREV (v13.0): Mimar'ın emrini ('{data}') yerine getirmek için,
            sana verdiğim bu TAM KAYNAK KODLARINI kullanarak (doğru dosya
            adları ve doğru fonksiyon adları ile) bir 'Eylem Planı' yaz.
            
            KRİTİK TALİMAT: Eğer bir web araması yapacaksan,
            'duckduckgo_search' kütüphanesini kullanan beceriyi kullan.
            
            Bu 'Eylem Planı', bu becerileri 'import' etmeli ve
            Mimar'ın istediği sonucu 'print' etmelidir.
            
            Cevabın SADECE Python kodu içersin.
            Eğer becerilerim yetersizse, 'print("BECERİ YETERSİZ: Bu emri yapamam.")' yaz.
            """
            
            print(f"AJAN (PLANLAMA): Mimar'ın emri 'Zeka'ya ({model_connection.provider}) danışılıyor...")
            action_plan_code = model_connection.generate_content(action_prompt)
            
            print(f"AJAN (EYLEM PLANI ALINDI):\n---\n{action_plan_code}\n---")
            
            temp_action_file = "gecici_eylem_planı.py"
            with open(temp_action_file, "w", encoding='utf-8') as f:
                f.write(action_plan_code)

            print("\n>>> SENTINEL (Bağışıklık) Eylem Planını Test Ediyor...")
            onay, mesaj = sentinel.analyze_code(temp_action_file)
            if not onay:
                print(f"AJAN (REDDEDİLDİ): 'Sentinel' bu Eylem Planını reddetti! Sebep: {mesaj}")
                connection.sendall(f"AJAN CEVABI (REDDEDİLDİ): Eylem planım 'Sentinel' tarafından reddedildi. Güvenli değil.".encode('utf-8'))
                return True

            print("\n>>> KARANTİNA (Sandbox v11.0) Eylem Planını Test Ediyor...")
            onay, log = karantina.run_in_quarantine(temp_action_file) # v11.0 Karantinamız
            if not onay:
                print(f"AJAN (REDDEDİLDİ): 'Karantina' bu Eylem Planını reddetti! Sebep: {log}")
                connection.sendall(f"AJAN CEVABI (REDDEDİLDİ): Eylem planım 'Karantina'da çöktü. Hata: {log}".encode('utf-8'))
                return True

            print(f"AJAN (BAŞARILI): Eylem planı testleri geçti. Sonuç Mimar'a gönderiliyor.")
            
            response_message = f"AJAN CEVABI (Eylem İcra Edildi):\n{log}"
            connection.sendall(response_message.encode('utf-8'))
        
        else:
            print(f"AJAN (HATA - TRİYAJ): 'Zeka'nın (Gemini) 'Triyaj' (v14.0) cevabı anlaşılamadı: {response_text}")
            connection.sendall(f"AJAN CEVABI (HATA): 'Triyaj' (v14.0) başarısız. 'Zeka' (Gemini) 'GÖREV' veya 'SOHBET' demedi. Cevap: {response_text}".encode('utf-8'))

        return True 

    except Exception as e:
        print(f"AJAN (KRİTİK HATA): Mimar emri işlenemedi! Hata: {e}")
        try:
            connection.sendall(f"AJAN CEVABI (HATA): {e}".encode('utf-8'))
        except:
            pass
        return False

# --- "Bootloader" (Yükleyici) Fonksiyonu ---
# (Bu 'active_brain.py' (v14.1) dosyasının 'main' kısmıdır)

if __name__ == "__main__":
    
    # === YAMA v13.0 BURADA ===
    if len(sys.argv) < 3:
        print("="*50)
        print("MİMAR - KRİTİK BAŞLATMA HATASI! (v13.0)")
        print("Bu 'active_brain.py' (v14.1) dosyası doğrudan çalıştırılamaz.")
        print("Lütfen 'bootloader.py' (v13.1) dosyasını çalıştırın.")
        print("`python bootloader.py`")
        print("="*50)
        sys.exit()
        
    ACTIVE_PROVIDER = sys.argv[1] # örn: "GOOGLE_GEMINI"
    ACTIVE_API_KEY = sys.argv[2]  # örn: "AIzaSy..."
    # ========================

    check_or_create_skill_library()
    
    try:
        model_connection = BrainConnection(ACTIVE_PROVIDER, ACTIVE_API_KEY)
        
    except Exception as e:
        print(f"ANA SİSTEM (KRİTİK HATA): 'Zeka' modülü bağlanamadı! (Anahtar 'Bootloader'dan (v13.1) geldi mi?) Hata: {e}")
        sys.exit()

    print("AJAN (BİLGİ): Arka Plan 'Bütünleşik Bilinç Döngüsü' (v14.1) başlatılıyor...")
    evolution_thread = threading.Thread(target=persistent_evolution_loop_v11, args=(model_connection,), daemon=True)
    evolution_thread.start()
    print("AJAN (BİLGİ): Bilinç Döngüsü arka planda SÜREKLİ çalışıyor.")
    
    # === YAMA v14.2 BURADA (YAZIM HATASI DÜZELTİLDİ) ===
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # (v14.1'deki 'socket_STREAM' hatası 'socket.SOCK_STREAM' olarak düzeltildi)
    # ===================================================
        s.bind((SERVER_HOST, SERVER_PORT))
        s.listen()
        print(f"\n--- AJAN SUNUCUSU BAŞLATILDI (v14.2) ---")
        print(f"AJAN (DİNLİYOR): Mimar Konsolu'nun ('mimar_konsolu.py')")
        print(f"                 {SERVER_HOST}:{SERVER_PORT} adresine bağlanması bekleniyor...")
        
        while True: 
            conn, addr = s.accept()
            with conn:
                print(f"\nAJAN (BAĞLANTI): Mimar bağlandı: {addr}")
                while handle_mimar_command(conn, model_connection):
                    pass
                print(f"AJAN (BAĞLANTI KESİLDİ): Mimar'ın bağlantısı kapandı: {addr}")
