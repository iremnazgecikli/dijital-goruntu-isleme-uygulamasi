import tkinter as tk
from tkinter import filedialog
import cv2
import numpy as np

class GoruntuEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Görüntü İşleme Proje Editörü")
        self.root.geometry("450x650")
        
        self.root.attributes('-topmost', True)
        
        self.secilen_dosya_yolu = None
        self.orijinal_resim = None

        self.lbl_bilgi = tk.Label(root, text="Lütfen önce Görüntü Oku butonuna basın", fg="#d32f2f", font=("Arial", 10, "bold"))
        self.lbl_bilgi.pack(pady=10)

        # --- ANA BUTONLAR ---
        self.btn_oku = tk.Button(root, text="1. Görüntü Oku", command=self.goruntu_oku, bg="#d4edda", fg="#152457", font=("Arial", 11, "bold"), relief="raised", bd=2)
        self.btn_oku.pack(pady=5, fill="x", padx=30)

        self.btn_gri = tk.Button(root, text="2. Griye Dönüştür", command=self.griye_cevir, bg="#d1ecf1", fg="#17899d", font=("Arial", 11, "bold"), relief="raised", bd=2)
        self.btn_gri.pack(pady=5, fill="x", padx=30)

        self.btn_blok = tk.Button(root, text="3. Sol Üst & Sağ Alt 10x10 Blok", command=self.blok_ekle, bg="#fff3cd", fg="#048513", font=("Arial", 11, "bold"), relief="raised", bd=2)
        self.btn_blok.pack(pady=5, fill="x", padx=30)

        self.btn_dpi = tk.Button(root, text="4. DPI / Çözünürlüğü Yarıya Düşür", command=self.dpi_dusur, bg="#f8d7da", fg="#721c24", font=("Arial", 11, "bold"), relief="raised", bd=2)
        self.btn_dpi.pack(pady=5, fill="x", padx=30)

        # --- EN ANLAMSIZ BİT ÇIKARMA VE FARK GÖRÜNTÜLEME BUTONU ---
        self.btn_lsb = tk.Button(root, text="5. En Anlamsız Biti Çıkar ve Farkı Göster", command=self.anlamsiz_biti_cikar, bg="#e2d9f3", fg="#563d7c", font=("Arial", 11, "bold"), relief="raised", bd=2)
        self.btn_lsb.pack(pady=5, fill="x", padx=30)

        # --- BİT DERİNLİĞİ ETİKETİ VE YAN YANA 4 BUTON ---
        self.lbl_bit = tk.Label(root, text="Gri Seviye (Bit) Dönüşümleri", fg="#333333", font=("Arial", 9, "bold"))
        self.lbl_bit.pack(pady=(8, 2))

        frame_bit = tk.Frame(root)
        frame_bit.pack(pady=5)

        self.btn_256 = tk.Button(frame_bit, text="256 Bit", command=lambda: self.bit_donustur(256), bg="#e2e3e5", fg="#383d41", font=("Arial", 9, "bold"), width=8)
        self.btn_256.pack(side="left", padx=4)

        self.btn_64 = tk.Button(frame_bit, text="64 Bit", command=lambda: self.bit_donustur(64), bg="#e2e3e5", fg="#383d41", font=("Arial", 9, "bold"), width=8)
        self.btn_64.pack(side="left", padx=4)

        self.btn_16 = tk.Button(frame_bit, text="16 Bit", command=lambda: self.bit_donustur(16), bg="#e2e3e5", fg="#383d41", font=("Arial", 9, "bold"), width=8)
        self.btn_16.pack(side="left", padx=4)

        self.btn_2 = tk.Button(frame_bit, text="2 Bit", command=lambda: self.bit_donustur(2), bg="#e2e3e5", fg="#383d41", font=("Arial", 9, "bold"), width=8)
        self.btn_2.pack(side="left", padx=4)
        # Laplace İşlemi Butonu
        self.btn_laplace = tk.Button(
            self.root, 
            text="Laplace İşlemi", 
            command=self.laplace_islemi, 
            bg="#262673", 
            fg="red", 
            font=("Arial", 10, "bold")
        )
        
        self.btn_laplace.pack(pady=5, padx=5) # Veya projendeki yerleşim şekline göre pack/grid yapabilirsin
        # Görüntü Negatifi Butonu
        self.btn_negatif = tk.Button(
            self.root, 
            text="Görüntü Negatifi", 
            command=self.goruntu_negatifi, 
            bg="#0284c7", 
            fg="blue", 
            font=("Arial", 10, "bold")
        )
        self.btn_negatif.pack(pady=5, padx=5)
        # Gama Dönüşümü Butonu
        self.btn_gama = tk.Button(
            self.root, 
            text="Gama Dönüşümü", 
            command=self.gama_donusumu, 
            bg="#8b5cf6", 
            fg="purple", 
            font=("Arial", 10, "bold")
        )
        self.btn_gama.pack(pady=5, padx=5)

    def goruntu_negatifi(self):
        if not hasattr(self, 'orijinal_resim') or self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return
        
        # Görüntünün negatifini alma formülü: Negatif = 255 - Orijinal Piksel Değeri
        negatif_resim = 255 - self.orijinal_resim
        
        # Sonucu ekranda göster ve kaydet
        print("Görüntü negatifi başarıyla alındı.")
        cv2.imshow("Goruntu Negatifi", negatif_resim)
        cv2.waitKey(1)
        
        dosya_adi = "/Users/macbook/Desktop/negatif_sonuc.jpg"
        cv2.imwrite(dosya_adi, negatif_resim)
    def goruntu_oku(self):
        dosya = filedialog.askopenfilename(title="Bir Görüntü Seçin", filetypes=[("Image Files", "*.jpg *.jpeg *.png")])
        if dosya:
            self.secilen_dosya_yolu = dosya
            self.orijinal_resim = cv2.imread(self.secilen_dosya_yolu)
            if self.orijinal_resim is not None:
                h, w, _ = self.orijinal_resim.shape
                self.lbl_bilgi.config(text=f"Seçilen dosya ({w}x{h})", fg="#155724")
                print(f"Basariyla okundu: {self.secilen_dosya_yolu} | Boyut: {w}x{h}")
                cv2.imshow("Secilen Orijinal Goruntu", self.orijinal_resim)
                cv2.waitKey(1)
            else:
                self.lbl_bilgi.config(text="Hata: Resim okunamadı!", fg="#d32f2f")
        else:
            print("Dosya secme islemi iptal edildi.")
    def gama_donusumu(self):
        if not hasattr(self, 'orijinal_resim') or self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return
        
        import numpy as np
        
        # Gama değeri (Örn: 2.2 koyu kısımları açmak için yaygındır)
        gamma = 2.2 
        
        # Normalizasyon (0-1 aralığına çevirme) ve gama formülü uygulanması
        normalized = self.orijinal_resim / 255.0
        gama_resim = np.power(normalized, gamma) * 255.0
        gama_resim = np.uint8(gama_resim) # Tekrar 8-bit formata dönüştür
        
        # Sonucu ekranda göster ve kaydet
        print(f"Gama dönüşümü (gamma={gamma}) başarıyla uygulandı.")
        cv2.imshow(f"Gama Donusumu (g={gamma})", gama_resim)
        cv2.waitKey(1)
        
        dosya_adi = f"/Users/macbook/Desktop/gama_sonuc.jpg"
        cv2.imwrite(dosya_adi, gama_resim)

    def griye_cevir(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        gri_resim = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("/Users/macbook/Desktop/arayuz_gri_resim.jpg", gri_resim)
        print("Gri resim masaüstüne kaydedildi.")
        cv2.imshow("Griye Donusturulmus", gri_resim)
        cv2.waitKey(1)

    def blok_ekle(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        yeni_goruntu = self.orijinal_resim.copy()
        h, w, _ = yeni_goruntu.shape
        yeni_goruntu[50:60, 50:60] = [255, 255, 255] 
        yeni_goruntu[h-70:h-60, w-70:w-60] = [255, 255, 255]
        cv2.imwrite("/Users/macbook/Desktop/arayuz_kose_bloklu.jpg", yeni_goruntu)
        print("Fotografa bloklar eklendi.")
        cv2.imshow("10x10 Beyaz Bloklar", yeni_goruntu)
        cv2.waitKey(1)

    def dpi_dusur(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        h_orijinal, w_orijinal, _ = self.orijinal_resim.shape
        yeni_genislik = w_orijinal // 2
        yeni_yukseklik = h_orijinal // 2
        dusuk_dpi_resim = cv2.resize(self.orijinal_resim, (yeni_genislik, yeni_yukseklik), interpolation=cv2.INTER_LINEAR)
        self.lbl_bilgi.config(text=f"DPI Dusuruldu: {yeni_genislik}x{yeni_yukseklik}", fg="#721c24")
        print(f"Yeni Çözünürlük: {yeni_genislik}x{yeni_yukseklik}")
        cv2.imwrite("/Users/macbook/Desktop/arayuz_dpi_dusuk.jpg", dusuk_dpi_resim)
        cv2.imshow("DPI Dusurulmus Goruntu", dusuk_dpi_resim)
        cv2.waitKey(1)

    def anlamsiz_biti_cikar(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        
        # 1. Orijinal görüntüyü griye çevir
        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        
        # 2. En anlamsız biti (LSB) çıkar (Bitwise AND ile en düşük bit 0 yapılır)
        anlamsiz_bit_cikarilmis = cv2.bitwise_and(gri, 254)
        
        # 3. İki görüntü arasındaki mutlak farkı hesapla
        fark_goruntusu = cv2.absdiff(gri, anlamsiz_bit_cikarilmis)
        
        # Fark çok küçük (0 veya 1) olduğu için net görünsün diye kontrastı (ölçeği) artırıyoruz
        fark_goruntusu_gorunur = cv2.multiply(fark_goruntusu, 50)
        
        self.lbl_bilgi.config(text="Bit Çıkarıldı ve Fark Görüntülendi", fg="#563d7c")
        print("En anlamsız bit çıkarıldı ve fark görüntüsü hesaplandı.")
        
        # Dosyaları masaüstüne kaydet
        cv2.imwrite("/Users/macbook/Desktop/arayuz_anlamsiz_bit_cikarilmis.jpg", anlamsiz_bit_cikarilmis)
        cv2.imwrite("/Users/macbook/Desktop/arayuz_fark_goruntusu.jpg", fark_goruntusu_gorunur)
        print("İşlenmiş görseller ve fark görüntüsü masaüstüne kaydedildi.")
        
        # 3 görüntüyü de yan yana (yatay olarak) birleştir: [Orijinal Gri | LSB Çıkarılmış | Fark Görüntüsü]
        uc_lU_yan_yana = np.hstack((gri, anlamsiz_bit_cikarilmis, fark_goruntusu_gorunur))
        
        # Yan yana gösterim penceresi
        cv2.imshow("Sol: Orijinal | Orta: Bit Cikarilmis | Sag: Fark Goruntusu", uc_lU_yan_yana)
        cv2.waitKey(1)
    def laplace_islemi(self):
        if not hasattr(self, 'orijinal_resim') or self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return
        
        # Resmi gri seviyeye dönüştür (Laplace genelde gri tonlarda uygulanır)
        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        
        # OpenCV ile Laplace filtresi uygulama (cv2.CV_64F veri kaybını önlemek için kullanılır)
        laplace_cikti = cv2.Laplacian(gri, cv2.CV_64F)
        
        # Görüntüyü tekrar 8-bit işaretsiz tam sayıya çevir
        laplace_cikti = cv2.convertScaleAbs(laplace_cikti)
        
        # Sonucu ekranda göster ve kaydet
        print("Laplace işlemi başarıyla uygulandı.")
        cv2.imshow("Laplace Kenar Tespiti", laplace_cikti)
        cv2.waitKey(1)
        
        # İsteğe bağlı olarak masaüstüne kaydedebilirsin:
        cv2.imwrite("/Users/macbook/Desktop/laplace_sonuc.jpg", laplace_cikti)
    def bit_donustur(self, seviye):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        
        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        faktor = 256 // seviye
        yeni_gri = (gri // faktor) * faktor
        
        self.lbl_bilgi.config(text=f"Görüntü {seviye} Seviye Yapıldı", fg="#17899d")
        print(f"Goruntu {seviye} seviye gri tona dönüştürüldü.")
        
        dosya_adi = f"/Users/macbook/Desktop/arayuz_{seviye}_seviye.jpg"
        cv2.imwrite(dosya_adi, yeni_gri)
        
        cv2.imshow(f"Gri Seviye - {seviye} Bit", yeni_gri)
        cv2.waitKey(1)
        # Laplace Butonu
        btn_laplace = tk.Button(
            self.root, 
            text="Laplace İşlemi", 
            command=self.laplace_islemi, 
            bg="#f43f5e", 
            fg="white", 
            font=("Arial", 10, "bold")
        )
        btn_laplace.pack(pady=5) # Veya projendeki yerleşim türüne göre (grid/place) ayarlayabilirsin

if __name__ == "__main__":
    root = tk.Tk()
    app = GoruntuEditorApp(root)
    root.mainloop()