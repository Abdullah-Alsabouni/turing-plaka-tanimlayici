#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final Odev 2: Turing Makinesi ile Arac Plaka Formati Taniyici
Taninan dil (format): NNLLNNN
    N -> Rakam (0-9)
    L -> Buyuk harf (A-Z)
Gecerli ornek : 55AB123 -> KABUL
Gecersiz ornek: 5AB123  -> RED

Bu program gercek bir tek bantli Turing Makinesi simulatorudur:
- Bant (tape), okuma/yazma kafasi (head)
- Durum kumesi (states)
- Giris alfabesi (0-9, A-Z), bant alfabesi (+ bosluk '_')
- Gecis fonksiyonu (transition function) -> bir sozluk olarak tablo halinde
- Baslangic durumu q0, kabul durumu q_accept, red durumu q_reject
- Her adimda: durum, okunan sembol, kafa hareketi, bant icerigi gosterilir
"""

BLANK = "_"          # bosluk sembolu
DIGITS = set("0123456789")
UPPERS = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

START_STATE = "q0"
ACCEPT_STATE = "q_accept"
REJECT_STATE = "q_reject"

# ---------------------------------------------------------------------------
# GECIS FONKSIYONU (TRANSITION FUNCTION)
# delta(durum, okunan_sembol) = (yeni_durum, yazilan_sembol, kafa_hareketi)
# Hareket: 'R' saga, 'L' sola, 'S' sabit (dur)
# Kosullari "if-else" ile degil, durumlarla modelliyoruz: her durum
# yalnizca belirli bir karakter sinifini kabul eder, aksi halde RED'e gecer.
# ---------------------------------------------------------------------------
def build_transition_function():
    delta = {}

    # q0: 1. karakter RAKAM olmali -> q1
    for d in DIGITS:
        delta[("q0", d)] = ("q1", d, "R")
    # q1: 2. karakter RAKAM olmali -> q2
    for d in DIGITS:
        delta[("q1", d)] = ("q2", d, "R")
    # q2: 3. karakter BUYUK HARF olmali -> q3
    for c in UPPERS:
        delta[("q2", c)] = ("q3", c, "R")
    # q3: 4. karakter BUYUK HARF olmali -> q4
    for c in UPPERS:
        delta[("q3", c)] = ("q4", c, "R")
    # q4: 5. karakter RAKAM olmali -> q5
    for d in DIGITS:
        delta[("q4", d)] = ("q5", d, "R")
    # q5: 6. karakter RAKAM olmali -> q6
    for d in DIGITS:
        delta[("q5", d)] = ("q6", d, "R")
    # q6: 7. karakter RAKAM olmali -> q7
    for d in DIGITS:
        delta[("q6", d)] = ("q7", d, "R")
    # q7: girdi tam burada bitmeli (bosluk gormeli) -> KABUL
    delta[("q7", BLANK)] = (ACCEPT_STATE, BLANK, "S")

    # Yukaridaki tablolarda olmayan her (durum, sembol) ikilisi otomatik
    # olarak RED'e goturulur (bkz. step()). Bu sayede:
    #  - beklenen yerde yanlis tur karakter -> RED
    #  - kucuk harf -> RED (UPPERS'da yok)
    #  - eksik karakter (erken bosluk) -> RED
    #  - fazla karakter (q7'de bosluk yerine karakter) -> RED
    return delta


TRANSITIONS = build_transition_function()


class TuringMachine:
    def __init__(self, input_string, verbose=True):
        # Bant: girdinin karakterleri + ucu acik bosluk
        self.tape = list(input_string) if input_string else [BLANK]
        self.head = 0
        self.state = START_STATE
        self.verbose = verbose
        self.step_count = 0

    def read(self):
        if 0 <= self.head < len(self.tape):
            return self.tape[self.head]
        return BLANK

    def tape_str(self):
        # Bant icerigini, kafanin uzerindeki karakteri [..] icinde gostererek yazar
        cells = self.tape + [BLANK]  # sagda en az bir bosluk goster
        out = []
        for i, ch in enumerate(cells):
            if i == self.head:
                out.append("[" + ch + "]")
            else:
                out.append(" " + ch + " ")
        return "".join(out)

    def step(self):
        symbol = self.read()
        key = (self.state, symbol)
        if key not in TRANSITIONS:
            # Tanimsiz gecis -> dogrudan RED durumu
            if self.verbose:
                print(f"  Adim {self.step_count:>2}: durum={self.state:<4} "
                      f"okunan='{symbol}'  -> TANIMSIZ GECIS -> {REJECT_STATE}")
            self.state = REJECT_STATE
            return False
        new_state, write_symbol, move = TRANSITIONS[key]
        # Yaz
        if self.head < len(self.tape):
            self.tape[self.head] = write_symbol
        # Cikti
        if self.verbose:
            print(f"  Adim {self.step_count:>2}: durum={self.state:<4} "
                  f"okunan='{symbol}'  yazilan='{write_symbol}'  hareket={move}  "
                  f"bant: {self.tape_str()}")
        self.step_count += 1
        # Durum ve kafa guncelle
        self.state = new_state
        if move == "R":
            self.head += 1
            if self.head >= len(self.tape):
                self.tape.append(BLANK)
        elif move == "L":
            self.head = max(0, self.head - 1)
        return True

    def run(self):
        if self.verbose:
            print(f"  Baslangic banti: {self.tape_str()}")
        while self.state not in (ACCEPT_STATE, REJECT_STATE):
            self.step()
        return self.state == ACCEPT_STATE


def recognize(plate, verbose=True):
    if verbose:
        print(f"\nGirdi: '{plate}'")
    tm = TuringMachine(plate, verbose=verbose)
    accepted = tm.run()
    result = "KABUL" if accepted else "RED"
    if verbose:
        print(f"  Son durum: {tm.state}")
        print(f"  SONUC: {result}")
    return result


def run_tests():
    print("=" * 70)
    print(" TEST: 5 GECERLI + 5 GECERSIZ GIRDI")
    print("=" * 70)
    valid = ["55AB123", "34TR456", "06AA789", "81ZX007", "99QW100"]
    invalid = ["5AB123", "555AB12", "34A1234", "AB34123", "34AB12X", "55ab123"]

    print("\n--- GECERLI BEKLENENLER (KABUL olmali) ---")
    for p in valid:
        r = recognize(p, verbose=False)
        print(f"  {p:<10} -> {r}")
    print("\n--- GECERSIZ BEKLENENLER (RED olmali) ---")
    for p in invalid:
        r = recognize(p, verbose=False)
        print(f"  {p:<10} -> {r}")


def main():
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_tests()
        return
    print("Turing Makinesi ile Arac Plaka Formati Taniyici (NNLLNNN)")
    plate = input("Plaka giriniz: ").strip()
    recognize(plate, verbose=True)


if __name__ == "__main__":
    main()
