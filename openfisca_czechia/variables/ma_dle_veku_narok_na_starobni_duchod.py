from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class ma_dle_veku_narok_na_starobni_duchod(Variable):
    value_type = bool
    entity = Osoba
    definition_period = MONTH
    default_value = False
    label = "Zda osoba dosáhla věku potřebného pro nárok na starobní důchod"
    documentation = """
    Důchodový věk stanoví § 32 a příloha č. 1 zákona č. 155/1995 Sb. podle ročníku
    narození, u žen i podle počtu vychovaných dětí. Model zjednodušuje a porovnává
    věk v celých letech s jednou hranicí pro všechny. Kdo má důchodový věk nižší
    (např. část 64letých nebo ženy se třemi a více dětmi), u toho je potřeba hodnotu
    zadat ručně.

    Proměnná říká jen to, že osoba dosáhla důchodového věku, ne že splňuje další
    podmínky nároku na starobní důchod.
    """

    def formula(osoba, period, parameters):
        vek = osoba("vek", period)

        return vek >= parameters(period).vek_pro_narok_na_starobni_duchod
