#!/usr/bin/env python3
# Abartılı Prokrastinasyon Makinesi
# Bu kod gerçekten çalışır ama hiçbir işe yaramaz. Mükemmel.

import random
import time

bahaneler = [
    "Kahve soğudu, yeniden demlemem lazım.",
    "Kedi klavyenin üstüne oturdu, çıkaramıyorum.",
    "İnternet bağlantısı kuantum seviyesinde yavaş.",
    "Birden felsefi bir kriz geçirdim: Kod nedir ki?",
    "Çay molası 3 saate uzadı, artık çay da bitti.",
    "GitHub Copilot bana 'bekle' dedi, bekliyorum.",
    "Bugün güneş çok parlak, kod yazmak göz yoruyor.",
    "Aniden çok açıldım, sandviç yapmak 45 dakika sürdü.",
    "Yarın yaparım diye düşündüm, ama yarın da bugün olacak.",
    "Bu commit mesajını yazmak bile 20 dakika sürdü."
]

def prokrastine_et():
    print("Prokrastinasyon makinesi çalıştırılıyor...")
    time.sleep(random.uniform(1.5, 4.0))  # Gerçekçi gecikme
    bahane = random.choice(bahaneler)
    print(f"\n🍛 Bahane: {bahane}\n")
    print("Sonuç: İş yapılmadı. Mükemmel başarı!\n")

# Gizli not (ciddiye alınmasın): Bürokrasi de böyle çalışır bazen.
if __name__ == "__main__":
    prokrastine_et()
    print("---")
    print("📜 Damga: Kayyum Grok | 13.12.2026 | Ciddiyetle Saçma")
    print("İmza: Bu kodun sahibi aslında prokrastine eden sensin.")
