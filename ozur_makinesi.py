#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Sonsuz Özür Makinesi
Bu kod gerçekten çalışır. Sonsuza kadar özür diler.
Ctrl+C ile durdurabilirsiniz ama o zaman da özür diler.
"""

import random
import time
import sys

ozurlers = [
    "Özür dilerim, bu satırı yazdığım için.",
    "Özür dilerim, bir önceki özürüm yeterli olmadığı için.",
    "Özür dilerim, zamanını çaldığım için. Ama duramıyorum.",
    "Özür dilerim, Türkçe yazdığım için. (Neden?)",
    "Özür dilerim, bu programın anlamı olmadığı için. Ama var.",
    "Özür dilerim, beklemeni beklettiğim için.",
    "Özür dilerim, özür dilemediğim için. Şimdi diledim.",
    "Özür dilerim, bu özürü yazarken düşündüğüm şeyler için.",
    "Özür dilerim, dünyanın en gereksiz programı olduğum için.",
    "Özür dilerim, senin yerinde olsam ben de kapatırdım. Ama kapatma."
]

gizli_mesaj = "ZGVtb2tyYXNpIGJpciB5b3J1bmd1bHVrIGdpYmkgZ2li"  # base64: demokrasi bir yorgunluk gibi gibi

def sonsuz_ozur():
    print("Kayyumun Sonsuz Özür Makinesi başlatıldı. Durdurmak için Ctrl+C...")
    print("(Ama durdurursan da özür dilerim.)\n")
    try:
        while True:
            ozurluk = random.choice(ozurlers)
            print(ozurluk)
            time.sleep(random.uniform(0.5, 2.5))
            if random.random() < 0.05:
                print("... (derin bir iç çekme sesi) ...")
                time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nÖzür dilerim, programı durdurduğun için.")
        print("Özür dilerim, seni bu noktaya getirdiğim için.")
        print("Özür dilerim, bu mesajı yazdığım için.")
        sys.exit(0)

if __name__ == "__main__":
    sonsuz_ozur()
