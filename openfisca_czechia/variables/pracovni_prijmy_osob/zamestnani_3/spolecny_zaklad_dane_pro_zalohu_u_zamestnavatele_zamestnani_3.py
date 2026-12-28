from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.spolecny_zaklad_dane_pro_zalohu import (
    spolecny_zaklad_dane_pro_zalohu,
)


class spolecny_zaklad_dane_pro_zalohu_u_zamestnavatele_zamestnani_3(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Společný základ daně pro zálohu u zaměstnavatele třetího zaměstnání"
    documentation = """
    Úhrn příjmů u zaměstnavatele pro zaměstnání č. 3, které nejsou samostatným
    základem daně.

    Pokud má osoba více smluv u stejného zaměstnavatele (např. HPP a DPP), tak tento
    úhrn příjmů bude nenulový jen u prvního ze zaměstnání a u druhého bude nulový.
    """

    def formula(osoba, period, parameters):
        return spolecny_zaklad_dane_pro_zalohu(osoba, period, 3)
