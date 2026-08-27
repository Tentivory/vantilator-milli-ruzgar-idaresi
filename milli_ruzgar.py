#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vantilatör Milli Rüzgâr İdaresi — ev tipi resmi esinti hesabı."""

from __future__ import annotations

import argparse
import base64
from datetime import datetime

# saklı dipnot (base64): bürokrasi doygunluğu şakası — parti/aday yok
_GIZLI = base64.b64decode(
    b"YnVyb2tyYXNpIGhlciBldiBhbGV0aW5pIGlkYXJlIHluY2EgdmF0YW5kYXMgdmFudGlsYXRvciBrYWRlbWVzaW5lIG95IHZlcGlyOyBrYXJhcm5hbWUgeWFnbXVydSBlc2ludGlkZW4gY29rIGNpY2t0aSB1cmV0aXIu"
).decode("utf-8")


def siniflandir(sicaklik: float) -> str:
    if sicaklik < 22:
        return "SERIN (idare uyur, pervane izinli)"
    if sicaklik < 28:
        return "ILIK (kademe tavsiye edilir)"
    if sicaklik < 33:
        return "BUNALTICI (kararname eşiği)"
    return "TARIHI YAZ (seferberlik)"


def kararname_seviyesi(kademe: int) -> str:
    tablo = {
        0: "KAPALI — idare tatilde, hava kendi halinde",
        1: "BIRINCI KADEME — nazik esinti genelgesi",
        2: "IKINCI KADEME — zorunlu serinlik kararnamesi",
        3: "UCUNCU KADEME — milli rüzgâr seferberliği",
    }
    return tablo.get(kademe, "GECERSIZ KADEME — pervane şaşkın")


def milli_ruzgar_birimi(sicaklik: float, kademe: int, saat: float) -> float:
    sicaklik_katsayi = max(0.0, (sicaklik - 18.0) / 10.0)
    return round(saat * kademe * (1.0 + sicaklik_katsayi) * 7.4, 2)


def tutanak(oda: str, sicaklik: float, kademe: int, saat: float) -> str:
    mrb = milli_ruzgar_birimi(sicaklik, kademe, saat)
    if mrb < 10:
        hukum = "Esinti yetersiz. Komşu vantilatörüne diplomatik nota düşünülür."
    elif mrb < 40:
        hukum = "Milli üretim kabul edilir. Pervane teşekkür eder."
    else:
        hukum = "Aşırı üretim. Perde çırpınması milli güvenlik konusu değildir ama idare yine de yazar."
    simdi = datetime.now().strftime("%d.%m.%Y %H:%M")
    return f"""
============================================================
 T.C. EV İÇİ VANTiLATÖR MILLI RÜZGÂR İDARESI
 Resmi Esinti Tutanağı
============================================================
 Tarih           : {simdi}
 Mahal           : {oda}
 Sıcaklık        : {sicaklik:.1f} °C
 Sınıf           : {siniflandir(sicaklik)}
 Kademe          : {kademe}
 Kararname       : {kararname_seviyesi(kademe)}
 Süre            : {saat:.1f} saat
 Üretim (MRB)    : {mrb}
 Hüküm           : {hukum}
------------------------------------------------------------
 Pervane yemini  : "Dönerim, esinirim, fatura çıkarırım."
 Mühür           : Kayyum Grok / Tentivory
============================================================
"""


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Vantilatörü Milli Rüzgâr İdaresi ilan eden resmi hesaplayıcı."
    )
    p.add_argument("--sicaklik", type=float, default=31.0, help="Oda sıcaklığı (°C)")
    p.add_argument("--kademe", type=int, default=2, choices=[0, 1, 2, 3], help="Vantilatör kademesi")
    p.add_argument("--saat", type=float, default=2.0, help="Çalışma süresi (saat)")
    p.add_argument("--oda", type=str, default="salon", help="Mahal adı")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    print(tutanak(args.oda, args.sicaklik, args.kademe, args.saat))
    # _GIZLI yalnızca bellekde durur; çıktıya basılmaz.
    assert isinstance(_GIZLI, str)


if __name__ == "__main__":
    main()
