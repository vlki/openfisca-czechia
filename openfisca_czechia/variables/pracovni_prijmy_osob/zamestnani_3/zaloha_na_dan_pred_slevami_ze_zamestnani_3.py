from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.zaloha_ze_samostatneho_zakladu import (
    zaloha_ze_samostatneho_zakladu,
)
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.zaloha_ze_spolecneho_zakladu import (
    zaloha_ze_spolecneho_zakladu,
)


class zaloha_na_dan_pred_slevami_ze_zamestnani_3(Variable):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Záloha na daň u zaměstnavatele třetího zaměstnání před uplatněním slev"
    documentation = """
    Součet zálohy ze společného a ze samostatného základu daně. Každá z nich má
    vlastní pravidla pro zaokrouhlení.

    Zálohu počítá každý plátce daně samostatně, včetně vlastní hranice pro vyšší
    sazbu daně. Souběh u více zaměstnavatelů se vyrovnává až v ročním zúčtování
    nebo v daňovém přiznání, které tento model nepokrývá.
    """

    def formula(osoba, period, parameters):
        spolecny_zaklad = osoba(
            "spolecny_zaklad_dane_pro_zalohu_u_zamestnavatele_zamestnani_3", period
        )
        samostatny_zaklad = osoba(
            "samostatny_zaklad_dane_pro_zalohu_u_zamestnavatele_zamestnani_3", period
        )

        return zaloha_ze_spolecneho_zakladu(
            spolecny_zaklad, period, parameters
        ) + zaloha_ze_samostatneho_zakladu(samostatny_zaklad, period, parameters)
