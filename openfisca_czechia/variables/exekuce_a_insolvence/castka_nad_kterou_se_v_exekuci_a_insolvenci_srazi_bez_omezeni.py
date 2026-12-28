from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class castka_nad_kterou_se_v_exekuci_a_insolvenci_srazi_bez_omezeni(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Částka, nad kterou se v exekuci a insolvenci sráží bez omezení"

    def formula(osoba, period, parameters):
        # § 4 nařízení vlády č. 595/2006 Sb.: částky se berou ve výši k 1. lednu
        # roku, do kterého spadá výplata mzdy.
        k_1_lednu = period.start.offset("first-of", "year")

        zm_jednotlivce = parameters(k_1_lednu).zivotni_minimum.jednotlivec
        normativni_najemne = osoba(
            "normativni_najemne_pro_vypocet_srazky_v_exekuci_nebo_insolvenci", period
        )
        energeticky_pausal = parameters(
            k_1_lednu
        ).dssp.slozka_na_bydleni.energeticky_pausal.jednoclenna_domacnost
        nasobek_ve_vypoctu_castky = parameters(
            period
        ).exekuce_a_insolvence.castka_nad_kterou_se_srazi_bez_omezeni

        return nasobek_ve_vypoctu_castky * (
            zm_jednotlivce + normativni_najemne + energeticky_pausal
        )
