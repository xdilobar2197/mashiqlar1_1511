# mashiqlar1_1511
from datetime import datetime

class BankHisobi:
    def __init__(self, balans):
        self.balans = balans

   
    def foiz_hisoblash(self):
        raise NotImplementedError()

    def pul_chiqarish(self, summa):
        raise NotImplementedError()


class OmonatHisobi(BankHisobi):
    MIN_QOLDIQ = 100_000

    def foiz_hisoblash(self):
        return self.balans * 0.05  

    def pul_chiqarish(self, summa, minimal_qoldiq=None):
        if minimal_qoldiq is None:
            minimal_qoldiq = self.MIN_QOLDIQ

        if self.balans - summa < minimal_qoldiq:
            return "Xato: minimal qoldiq talabi buzildi!"
        
        self.balans -= summa
        return f"Pul yechildi. Yangi balans: {self.balans}"


class KreditHisobi(BankHisobi):
    def foiz_hisoblash(self):
        return self.balans * 0.25 

    def pul_chiqarish(self, summa, jarima_foiz=0.02):
        jarima = summa * jarima_foiz
        jami = summa + jarima

        if self.balans < jami:
            return "Xato: balans yetarli emas!"

        self.balans -= jami
        return f"{summa} yechildi (+{jarima} jarima). Balans: {self.balans}"


class InvestitsiyaHisobi(BankHisobi):
    def foiz_hisoblash(self):
        return self.balans * 0.12  

    def pul_chiqarish(self, summa, sana=None):
        if sana is None:
            sana = datetime.now()

        if sana.weekday() > 4:
            return "Xato: faqat ish kunlarida pul yechish mumkin!"

        if self.balans < summa:
            return "Xato: balans yetarli emas!"

        self.balans -= summa
        return f"Pul yechildi. Yangi balans: {self.balans}"
