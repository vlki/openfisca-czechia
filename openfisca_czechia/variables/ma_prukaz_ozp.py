from openfisca_core.indexed_enums import Enum
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class PrukazOzp(Enum):
    __order__ = "bez_prukazu tp ztp ztpp"
    bez_prukazu = "Bez průkazu"
    tp = "TP"
    ztp = "ZTP"
    ztpp = "ZTP/P"


class ma_prukaz_ozp(Variable):
    value_type = Enum
    possible_values = PrukazOzp
    default_value = PrukazOzp.bez_prukazu
    entity = Osoba
    definition_period = MONTH
    label = "Jaký průkaz osoby se zdravotním postižením osoba má"
