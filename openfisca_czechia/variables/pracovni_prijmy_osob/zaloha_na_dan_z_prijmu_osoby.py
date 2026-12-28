from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class zaloha_na_dan_z_prijmu_osoby(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Celková záloha na daň z příjmu osoby ze všech zaměstnání"
    documentation = """
    Součet zálohy po slevách u zaměstnavatele, u kterého je podepsané prohlášení
    k dani, a záloh u ostatních zaměstnavatelů, kde se slevy neuplatňují. Pokud
    daňový bonus převýší zálohy u ostatních zaměstnavatelů, je výsledek záporný.
    """

    def formula(osoba, period, parameters):
        zaloha_u_zamestnavatele_s_prohlasenim = osoba(
            "zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_po_slevach",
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
