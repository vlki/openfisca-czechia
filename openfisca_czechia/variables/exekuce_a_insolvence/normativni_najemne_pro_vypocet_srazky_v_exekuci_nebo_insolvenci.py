import numpy as np

from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class normativni_najemne_pro_vypocet_srazky_v_exekuci_nebo_insolvenci(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Normativní nájemné pro výpočet srážky v exekuci nebo insolvenci"

    def formula(osoba, period, parameters):
        """
        Normativní nájemné v obci s alespoň 70 000 obyvateli (do konce roku 2026)
        """

        # § 4 nařízení vlády č. 595/2006 Sb.: částka se bere ve výši k 1. lednu
        # roku, do kterého spadá výplata mzdy.
        k_1_lednu = period.start.offset("first-of", "year")

        return parameters(
            k_1_lednu
        ).dssp.slozka_na_bydleni.normativni_najemne_dle_velikosti_obce.pro_nezranitelne.jednoclenna_domacnost.obec_70000_obyvatel_a_vice

    def formula_2027_01_01(osoba, period, parameters):
        """
        Průměr normativního nájemného ze všech okresů (od roku 2027)
        """

        k_1_lednu = period.start.offset("first-of", "year")

        normativy = parameters(
            k_1_lednu
        ).dssp.slozka_na_bydleni.normativni_najemne_dle_okresu

        prumer = np.mean(
            [
                normativy[kraj][okres].jednoclenna_domacnost.nezranitelna
                for kraj in normativy
                for okres in normativy[kraj]
            ]
        )

        # Nařízení způsob zaokrouhlení průměru neurčuje, zaokrouhlujeme na celé koruny
        return np.round(prumer)
