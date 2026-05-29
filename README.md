# Turing Makinesi ile Araç Plaka Formatı Tanıyıcı

Tek bantlı deterministik Turing Makinesi kullanarak Türk araç plaka formatını (`NNLLNNN`) tanıyan Python simülatörü.

## Tanınan Format

```
N N L L N N N
```

| Konum | Beklenen | Açıklama |
|-------|----------|----------|
| 1 | `N` | Rakam (0–9) |
| 2 | `N` | Rakam (0–9) |
| 3 | `L` | Büyük harf (A–Z) |
| 4 | `L` | Büyük harf (A–Z) |
| 5 | `N` | Rakam (0–9) |
| 6 | `N` | Rakam (0–9) |
| 7 | `N` | Rakam (0–9) |

Toplam uzunluk tam **7 karakter** olmalıdır. Fazla veya eksik karakter, küçük harf, yanlış konumda karakter → **RED**.

**Geçerli örnekler:** `55AB123`, `34TR456`, `06AA789`  
**Geçersiz örnekler:** `5AB123` (eksik rakam), `55ab123` (küçük harf), `34A1234` (harf yeri yanlış)

## Nasıl Çalışır?

Makine 7 veri durumu (`q0`–`q6`) + 1 kabul (`q_accept`) + 1 red (`q_reject`) durumundan oluşur. Her durum yalnızca beklenen karakter sınıfını kabul eder:

```
q0 --(rakam)--> q1 --(rakam)--> q2 --(büyük harf)--> q3
q3 --(büyük harf)--> q4 --(rakam)--> q5 --(rakam)--> q6
q6 --(rakam)--> q7 --(boşluk)--> q_accept
```

Tanımsız herhangi bir geçiş doğrudan `q_reject` durumuna götürür.

**Geçiş fonksiyonu:** `delta[(durum, sembol)] = (yeni_durum, yazılan_sembol, kafa_hareketi)`

## Gereksinimler

- Python 3.6+
- Ek kütüphane gerekmez.

## Çalıştırma

### Elle Giriş (Etkileşimli mod)

```bash
python plaka_tanimlayici.py
```

Plakayı girin; Turing Makinesi her adımı bant durumunu göstererek çalışır:

```
Plaka giriniz: 55AB123
```

### Hazır Test Senaryoları (--test)

```bash
python plaka_tanimlayici.py --test
```

5 geçerli + 6 geçersiz plakayı otomatik test eder:

**Geçerli (KABUL beklenir):**
`55AB123`, `34TR456`, `06AA789`, `81ZX007`, `99QW100`

**Geçersiz (RED beklenir):**
`5AB123`, `555AB12`, `34A1234`, `AB34123`, `34AB12X`, `55ab123`

## Örnek Çıktı

```
Girdi: '55AB123'
  Baslangic banti:  [5]  5   A   B   1   2   3   _
  Adim  0: durum=q0   okunan='5'  yazilan='5'  hareket=R  bant: ...
  ...
  Son durum: q_accept
  SONUC: KABUL

Girdi: '5AB123'
  ...
  Son durum: q_reject
  SONUC: RED
```

## Turing Makinesi Özellikleri

- **Durum sayısı:** 9 (q0–q7, q_accept, q_reject)
- **Geçiş fonksiyonu:** Python sözlüğü (`delta[(durum, sembol)] = (yeni_durum, yazılan, hareket)`)
- **Kafa hareketleri:** `R` (sağ), `S` (sabit)
- **Kabul durumu:** `q_accept`
- **Red durumu:** `q_reject` (tanımsız geçiş → otomatik red)
- **Bant:** Girdi karakterleri + sağda açık boşluk
