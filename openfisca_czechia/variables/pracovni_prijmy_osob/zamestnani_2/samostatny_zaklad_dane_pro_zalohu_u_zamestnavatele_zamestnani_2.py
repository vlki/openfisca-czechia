from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.samostatny_zaklad_dane_pro_zalohu import (
    samostatny_zaklad_dane_pro_zalohu,
)


class samostatny_zaklad_dane_pro_zalohu_u_zamestnavatele_zamestnani_2(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Samostatný základ daně pro zálohu u zaměstnavatele druhého zaměstnání"
    documentation = """
    Úhrn příjmů u zaměstnavatele pro zaměstnání č. 2, které jsou samostatným
    základem daně. Do konce roku 2026 se tyto příjmy danily srážkou, proto je základ
    pro zálohu nulový.

    Pokud má osoba více smluv u stejného zaměstnavatele (např. HPP a DPP), tak tento
    úhrn příjmů bude nenulový jen u prvního ze zaměstnání a u druhého bude nulový.
    """

    def formula_2027_01_01(osoba, period, parameters):
        return samostatny_zaklad_dane_pro_zalohu(osoba, period, 2)
