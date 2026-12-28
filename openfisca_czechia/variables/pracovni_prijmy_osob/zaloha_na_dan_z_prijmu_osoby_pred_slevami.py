from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class zaloha_na_dan_z_prijmu_osoby_pred_slevami(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = (
        "Celková záloha na daň z příjmu osoby ze všech zaměstnání před uplatněním slev"
    )

    def formula(osoba, period, parameters):
        zaloha_u_zamestnavatele_s_prohlasenim = osoba(
            "zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_pred_slevami",
            period,
        )
        zaloha_u_zamestnavatelu_bez_prohlaseni = osoba(
            "zaloha_na_dan_z_prijmu_osoby_u_zamestnavatelu_bez_podepsaneho_prohlaseni",
            period,
        )

        return (
            zaloha_u_zamestnavatele_s_prohlasenim
            + zaloha_u_zamestnavatelu_bez_prohlaseni
        )
