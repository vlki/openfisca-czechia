from openfisca_core.model_api import where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class sleva_na_studenta(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Měsíční sleva na dani na studenta"
    documentation = """
    Sleva podle § 35ba odst. 1 písm. f) a § 35bc zákona o daních z příjmů, platí od
    1. 1. 2027. Uplatní se jen ze zálohy u zaměstnavatele, u kterého je podepsané
    prohlášení k dani, a nejvýše do nuly.
    """

    def formula_2027_01_01(osoba, period, parameters):
        vek = osoba("vek", period)
        soustavne_se_pripravuje_na_budouci_povolani = osoba(
            "soustavne_se_pripravuje_na_budouci_povolani", period
        )
        studuje_prezencni_doktorsky_program = osoba(
            "studuje_prezencni_doktorsky_program", period
        )

        parametry_slevy = parameters(period).dpfo.sleva_na_studenta

        ma_narok_na_slevu = (
            soustavne_se_pripravuje_na_budouci_povolani
            & (vek < parametry_slevy.vekova_hranice)
        ) | (
            studuje_prezencni_doktorsky_program
            & (vek < parametry_slevy.vekova_hranice_pro_prezencni_doktorske_studium)
        )

        return where(ma_narok_na_slevu, parametry_slevy.castka, 0)
