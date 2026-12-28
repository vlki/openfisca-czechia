from openfisca_core.model_api import max_
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class danovy_bonus_osoby(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Daňový bonus uplatněný u osoby"

    def formula(osoba, period, parameters):
        zaloha_u_zamestnavatele_s_prohlasenim = osoba(
            "zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_po_slevach",
            period,
        )

        return max_(-zaloha_u_zamestnavatele_s_prohlasenim, 0)
