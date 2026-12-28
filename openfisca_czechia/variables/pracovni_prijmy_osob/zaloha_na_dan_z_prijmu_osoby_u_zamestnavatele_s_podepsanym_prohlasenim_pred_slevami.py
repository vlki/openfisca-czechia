from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.indexy_zamestnani import (
    INDEXY_ZAMESTNANI,
)


class zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_pred_slevami(
    Variable
):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Záloha na daň z příjmu osoby u zaměstnavatele s podepsaným prohlášením k dani před uplatněním slev"

    def formula(osoba, period, parameters):
        zaloha = 0.0
        for index in INDEXY_ZAMESTNANI:
            je_podepsane_prohlaseni = osoba(
                f"je_podepsane_prohlaseni_k_dani_u_zamestnani_{index}", period
            )

            zaloha = zaloha + where(
                je_podepsane_prohlaseni,
                osoba(f"zaloha_na_dan_pred_slevami_ze_zamestnani_{index}", period),
                0,
            )

        return zaloha
