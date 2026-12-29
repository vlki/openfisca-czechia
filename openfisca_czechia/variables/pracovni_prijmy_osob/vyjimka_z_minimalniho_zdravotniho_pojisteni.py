from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.ma_prukaz_ozp import PrukazOzp


class vyjimka_z_minimalniho_zdravotniho_pojisteni(Variable):
    value_type = bool
    entity = Osoba
    definition_period = MONTH
    default_value = False
    label = "Výjimka z minimálního zdravotního pojištění"
    documentation = """
    Podle § 3 odst. 8 zákona č. 592/1992 Sb. se minimální vyměřovací základ nevztahuje
    na vyjmenované zaměstnance, a to pokud u nich důvod trvá po celý kalendářní měsíc.
    Přehled vede např. VZP:
    https://www.vzp.cz/platci/informace/zamestnavatel/vymerovaci-zaklad-a-vypocet-pojistneho/pro-koho-neplati-povinnost-dodrzet-minimalni-vymerovaci-zaklad

    Model z toho pokrývá:

    1. osoby, za které platí pojistné stát -- plati_stat_zdravotni_pojisteni,
    2. držitele průkazu ZTP nebo ZTP/P -- ma_prukaz_ozp,
    3. osoby, které dosáhly věku pro nárok na starobní důchod, ale nesplňují další
       podmínky pro jeho přiznání -- ma_dle_veku_narok_na_starobni_duchod. Model
       nezná důvod, proč osoba důchod nemá, a výjimku tak dává i tomu, kdo na důchod
       nárok má, ale nepobírá ho.

    Nepokrývá:

    1. osoby souběžně vykonávající samostatnou výdělečnou činnost a odvádějící z ní
       zálohy aspoň z minimálního vyměřovacího základu; model příjmy z podnikání zatím
       neobsahuje.
    """

    def formula(osoba, period, parameters):
        plati_stat_zdravotni_pojisteni = osoba("plati_stat_zdravotni_pojisteni", period)

        # § 3 odst. 8 písm. a)
        prukaz_ozp = osoba("ma_prukaz_ozp", period)
        ma_prukaz_ztp_nebo_ztpp = (prukaz_ozp == PrukazOzp.ztp) | (
            prukaz_ozp == PrukazOzp.ztpp
        )

        # § 3 odst. 8 písm. b)
        ma_duchodovy_vek = osoba("ma_dle_veku_narok_na_starobni_duchod", period)

        return (
            plati_stat_zdravotni_pojisteni | ma_prukaz_ztp_nebo_ztpp | ma_duchodovy_vek
        )
