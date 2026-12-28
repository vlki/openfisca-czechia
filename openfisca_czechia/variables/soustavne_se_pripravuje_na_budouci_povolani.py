from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class soustavne_se_pripravuje_na_budouci_povolani(Variable):
    value_type = bool
    entity = Osoba
    label = "Zda se osoba soustavně připravuje na budoucí povolání"
    definition_period = MONTH
    default_value = False
