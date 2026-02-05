# 1. Two Sum (İki Sayının Toplamı)

**Zorluk:** Kolay (Easy)  
**Dil:** Python 3

## 📝 Soru Açıklaması
Verilen bir tam sayı dizisi (`nums`) ve bir hedef tam sayı (`target`) içerisinde, toplamları hedefe eşit olan iki sayının indekslerini döndürün.

Her girdinin tam olarak bir çözümü olduğunu varsayabilir ve aynı elemanı iki kez kullanamazsınız.

---

## 🚀 Örnekler

**Örnek 1:**
- **Girdi:** `nums = [2,7,11,15]`, `target = 9`
- **Çıktı:** `[0,1]`
- **Açıklama:** `nums[0] + nums[1] == 9` (2 + 7), bu yüzden çıktı `[0, 1]`.

**Örnek 2:**
- **Girdi:** `nums = [3,2,4]`, `target = 6`
- **Çıktı:** `[1,2]`

**Örnek 3:**
- **Girdi:** `nums = [3,3]`, `target = 6`
- **Çıktı:** `[0,1]`

---

## 💡 Çözüm Yaklaşımı (Hash Map)
Bu soruda **Tek Geçişli Hash Table (Sözlük)** yöntemi kullanılmıştır. 
- Diziyi bir kez dönerken her sayı için farkı (`target - x`) hesaplıyoruz.
- Eğer bu fark `seen` sözlüğünde (hash map) varsa, çözüm anında bulunur.
- Yoksa, sayıyı ve bulunduğu indeksi sözlüğe kaydediyoruz.

**Karmaşıklık Analizi:**
- **Zaman Karmaşıklığı:** $O(n)$ - Diziyi tek bir döngü ile tarıyoruz.
- **Alan Karmaşıklığı:** $O(n)$ - En kötü durumda tüm elemanları sözlükte tutuyoruz.

---

## 💻 Nasıl Çalıştırılır?
Terminalde bu klasöre girin ve şunu çalıştırın:
```bash
python solution.py