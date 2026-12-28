from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.je_prijem_samostatnym_zakladem_dane import (
    je_prijem_samostatnym_zakladem_dane,
)


class je_prijem_ze_zamestnani_2_samostatnym_zakladem_dane(Variable):
    value_type = bool
    entity = Osoba
    definition_period = MONTH
    label = "Zda je příjem z druhého zaměstnání samostatným základem daně"
    documentation = """
    Rozlišuje, zda příjem podle § 6 odst. 4 zákona o daních z příjmů tvoří samostatný
    základ daně, nebo spadá do společného základu daně u zaměstnavatele. Samostatný
    základ se do konce roku 2026 daní srážkou, od 1. 1. 2027 zálohou.
    """

    def formula(osoba, period, parameters):
        return je_prijem_samostatnym_zakladem_dane(osoba, period, parameters, 2)
