import requests
import os

def pdf_indirme(url_listesi):
    folder = r"C:\Users\muham\OneDrive\Masaüstü\Pdf Translator\PDF_Translator\İnput"
    os.makedirs(folder, exist_ok=True)
    sayac = 1

    for url in url_listesi:
        print(f"\n📥 {sayac}. PDF indiriliyor: {url}")
        response = requests.get(url, timeout=15)

        if response.status_code == 200 and len(response.content) > 1000:
            filename = f"İnput_{sayac}.pdf"
            save_path = os.path.join(folder, filename)

            with open(save_path, "wb") as f:
                f.write(response.content)

            print(f"✅ {sayac}. PDF indirildi: {save_path}")
            sayac += 1
        else:
            print("⚠️ Hata: PDF indirilemedi veya içerik geçersiz.")

    print("\n🎯 Tüm geçerli indirmeler tamamlandı.")
