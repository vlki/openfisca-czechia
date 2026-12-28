from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.je_prijem_samostatnym_zakladem_dane import (
    je_prijem_samostatnym_zakladem_dane,
)


class podleha_prijem_ze_zamestnani_1_srazkove_dani(Variable):
    value_type = bool
    entity = Osoba
    definition_period = MONTH
    label = "Zda příjem z prvního zaměstnání podléhá srážkové dani"
    documentation = """
    Podle § 6 odst. 4 zákona o daních z příjmů podléhá příjem srážkové dani, pokud
    u zaměstnavatele není podepsané prohlášení k dani a úhrn příjmů u téhož
    zaměstnavatele nedosáhne částky rozhodné pro účast na nemocenském pojištění.
    Tato logika je ve sdílené funkci je_prijem_samostatnym_zakladem_dane.
    """
    end = "2026-12-31"

    def formula(osoba, period, parameters):
        return je_prijem_samostatnym_zakladem_dane(osoba, period, parameters, 1)
