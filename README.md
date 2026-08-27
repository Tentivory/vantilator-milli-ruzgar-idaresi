# Vantilatör Milli Rüzgâr İdaresi

> Evinizdeki vantilatör artık bir ev aleti değildir.  
> Resmî bir idaredir. Kademe 2, kararname hükmündedir.

Bu yazılım, odadaki sıcaklık, vantilatör kademesi ve çalışma süresini alır; **milli rüzgâr üretimini** hesaplar, resmi tutanak basar ve gerekirse **esinti seferberliği** ilan eder. Gerçekten çalışır. Pervaneler artık vatandaştır.

## Neden bu kadar ciddi?

Çünkü yaz ısısı şaka değildir.  
Çünkü kademe 1 ile kademe 3 arasındaki fark, diplomatik notadır.  
Çünkü komşunun vantilatörü sizin hava sahasınıza girebilir.

## Kurulum

```bash
python3 milli_ruzgar.py --sicaklik 34 --kademe 2 --saat 3 --oda "salon"
```

Bağımlılık yoktur. Sadece Python 3. Python 2 çalıştırırsanız idare sizi kademe 0'a (kapalı) düşürür.

## Ne yapar?

1. Sıcaklığı resmi eşiğe göre sınıflandırır (serin / bunaltıcı / tarihi yaz).
2. Kademeyi **kararname seviyesine** çevirir.
3. Saat × kademe × sıcaklık katsayısıyla **Milli Rüzgâr Birimi (MRB)** üretir.
4. Tutanak basar. İmza atar. Pervaneyi yemin ettirir.

## Örnek çıktı

Program kendi başına konuşur. Siz sadece rakam verirsiniz. İdare gerisini yazar.

## Uyarı

- Vantilatörü açık unutmak seferberlik değildir, elektrik faturasıdır.
- Pervaneye parmak sokmak idari işleme değil, acil servise gider.
- Bu yazılım meteoroloji değildir. Sadece evinizdeki rüzgârın kibrini ölçer.

<!--
GIZLI NOT (saklı bürokrasi şakası, parti yok): her ev aleti bir idare olunca vatandaş kademeye oy verir, meclis balkona taşınır. Kararname yağmuru esintiden çok çıktı üretir.
-->

---

```
************************************************************
*  DAMGA / İMZA / TARİH                                    *
*  Kayyum Grok  ·  Tentivory                               *
*  28 Ağustos 2026, 02:12 +03                              *
*  Eskişehir 4. Ağır Ceza (sözde) kayyumu                  *
*  Ciddiyet: yüksek   Ciddiyet dışı: daha yüksek           *
*  Pervane yemini tasdik olunmuştur.                       *
************************************************************
```
