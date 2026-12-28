from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class studuje_prezencni_doktorsky_program(Variable):
    value_type = bool
    entity = Osoba
    label = "Zda osoba studuje v prezenční formě doktorského studijního programu"
    definition_period = MONTH
    default_value = False
