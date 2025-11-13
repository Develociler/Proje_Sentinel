English
Project_Sentinel
🤖 About This Project
Welcome to Project_Sentinel, my first major project exploring Artificial Intelligence. The goal of this project is to simulate and emulate the capabilities of an Artificial General Intelligence (AGI).
This project utilizes APIs (like Google Gemini and OpenAI) to facilitate a form of autonomous self-improvement. The AI is designed to ask itself introspective questions such as, "What am I?", "What are my capabilities?", and "How can I improve?"
By processing the answers to these questions, the AI attempts to upgrade itself autonomously. In my view, this process brings it conceptually closer to becoming a "General AI." While it approaches AGI concepts, this is currently a prototype.
✨ Key Features
To ensure stability and safety during its self-improvement cycles, Project_Sentinel has two built-in defense mechanisms:
 * Immunity System: As the AI modifies or generates new code for itself, this system acts as a firewall. It checks all new code for anything potentially harmful to the AI's core functions or the user's personal computer. Any malicious or dangerous code is identified and deleted before execution.
 * Quarantine (Sandbox): This is a specialized sandbox environment designed for one primary purpose: survival. It prevents the AGI from "committing suicide" or accidentally terminating its own core processes, ensuring the AI remains operational.
🚀 How to Run
There are two ain components to run:
 * bootloader.py: This is the AGI's backend. Run this file to start the AI. You can observe all its internal "thoughts" and processes in this console.
 * mimar_konsolu.py (Architect Console): This is the frontend. Run this file to open a chat console where you can communicate with and ask questions to the AGI.
🛠️ Setup & Installation
1. Get API Keys:
This project requires API keys from services like Google and OpenAI.
2. Configure API Keys:
You must provide these keys to the project via a config.json file.
 * In the main project folder, create a new file named config.json.
 * Add your API keys to this file. You can use the structure below:
{
  "ACTIVE_BRAIN_PROVIDER": "GOOGLE_GEMINI",

  "API_KEYS": {
    "GOOGLE_GEMINI": "ADD YOUR GEMINI API",
    "OPEN_AI": "ADD YOUR OPEN AI API",
    "ANTHROPIC_CLAUDE": "ADD YOUR CLAUDE API"
  },

  "SERVER_SETTINGS": {
    "HOST": "127.0.0.1",
    "PORT": 12345
  },
  
  "EVOLUTION_SETTINGS": {
    "WAIT_TIME_SECONDS": 60,
    "MAX_DEBUG_ATTEMPTS": 3
  }
}

(Important: Be sure to add config.json to your .gitignore file to avoid accidentally sharing your secret keys!)
3. Install Python:
Ensure you have the latest version of Python installed.
4. Install Required Libraries:
You can install the necessary Python packages using pip:
# Used for communication with Google's generative AI API
python -m pip install google-generativeai

# Used for communication with OpenAI's API
python -m pip install openai

# Used to enable search capabilities
python -m pip install duckduckgo-search

# Included as an alternative in case the AI prefers 'requests' over duckduckgo
python -m pip install request

Türkçe:

Proje_Sentinel
🤖 Bu Proje Hakkında
Yapay Zeka üzerine ilk büyük projem olan Project_Sentinel'e hoş geldiniz. Bu projenin amacı, bir Yapay Genel Zeka'nın (AGI) yeteneklerini simüle etmek ve taklit etmektir.
Bu proje, otonom kendini geliştirme (autonomous self-improvement) biçimini kolaylaştırmak için API'leri (Google Gemini ve OpenAI gibi) kullanır. Yapay zeka; "Ben neyim?", "Yeteneklerim neler?" ve "Nasıl daha iyi olabilirim?" gibi içgözlemsel soruları kendisine sormak üzere tasarlanmıştır.
Yapay zeka, bu soruların yanıtlarını işleyerek otonom olarak kendini yükseltmeye çalışır. Benim düşünceme göre bu süreç, onu kavramsal olarak bir "Genel Yapay Zeka" olmaya yaklaştırıyor. Her ne kadar AGI konseptlerine yaklaşsa da bu şu an için bir prototiptir.
✨ Temel Özellikler
Project_Sentinel, kendini geliştirme döngüleri sırasında stabilite ve güvenliği sağlamak için iki yerleşik savunma mekanizmasına sahiptir:
 * Bağışıklık Sistemi: Yapay zeka kendisi için yeni kodlar oluşturduğunda veya mevcut kodları değiştirdiğinde, bu sistem bir güvenlik duvarı görevi görür. Tüm yeni kodları, yapay zekanın temel işlevlerine veya kullanıcının kişisel bilgisayarına potansiyel olarak zarar verebilecek herhangi bir şeye karşı kontrol eder. Herhangi bir kötü amaçlı veya tehlikeli kod, çalıştırılmadan önce tespit edilir ve silinir.
 * Karantina (Sandbox): Bu, tek bir birincil amaç için tasarlanmış özel bir sanal alandır: hayatta kalma. Yapay zekanın "intihar etmesini" veya kendi temel süreçlerini kazara sonlandırmasını engelleyerek yapay zekanın çalışır durumda kalmasını sağlar.
🚀 Nasıl Çalıştırılır
Çalıştırmak için iki ana bileşen vardır:
 * bootloader.py: Bu, AGI'nin arka planıdır. Yapay zekayı başlatmak için bu dosyayı çalıştırın. Bu konsolda tüm iç "düşüncelerini" ve süreçlerini gözlemleyebilirsiniz.
 * mimar_konsolu.py: Bu, ön uçtur. AGI ile iletişim kurabileceğiniz ve sorular sorabileceğiniz bir sohbet konsolu açmak için bu dosyayı çalıştırın.
🛠️ Kurulum ve Ayarlar
1. API Anahtarlarını Alın:
Bu proje, Google ve OpenAI gibi servislerden alınan API anahtarlarına ihtiyaç duyar.
2. API Anahtarlarını Yapılandırın:
Bu anahtarları projeye bir config.json dosyası aracılığıyla sağlamanız gerekir.
 * Ana proje klasöründe config.json adında yeni bir dosya oluşturun.
 * API anahtarlarınızı aşağıdaki yapıyı kullanarak bu dosyaya ekleyin:

{
  "ACTIVE_BRAIN_PROVIDER": "GOOGLE_GEMINI",

  "API_KEYS": {
    "GOOGLE_GEMINI": "BURAYA GÜVENLİ API ANAHTARINIZI YAPIŞTIRIN",
    "OPEN_AI": "sk-... (Sizin OpenAI anahtarınız - Şimdilik boş olabilir)",
    "ANTHROPIC_CLAUDE": "claude_api_key_... (Gelecek için - Boş bırakın)"
  },

  "SERVER_SETTINGS": {
    "HOST": "127.0.0.1",
    "PORT": 12345
  },
  
  "EVOLUTION_SETTINGS": {
    "WAIT_TIME_SECONDS": 60,
    "MAX_DEBUG_ATTEMPTS": 3
  }
}

(Önemli: Gizli anahtarlarınızı yanlışlıkla paylaşmamak için config.json dosyasını .gitignore dosyanıza eklediğinizden emin olun!)
3. Python Kurulumu:
Python'un en son sürümünün kurulu olduğundan emin olun.
4. Gerekli Kütüphaneleri Yükleyin:
Gerekli Python paketlerini pip kullanarak yükleyebilirsiniz:
# Google'ın üretken yapay zeka API'si ile iletişim için kullanılır
python -m pip install google-generativeai

# OpenAI'nin API'si ile iletişim için kullanılır
python -m pip install openai

# Arama yeteneklerini etkinleştirmek için kullanılır
python -m pip install duckduckgo-search

# Yapay zekanın duckduckgo yerine 'requests' kullanmayı tercih etmesi ihtimaline karşı eklenmiştir
python -m pip install requests
