from openfisca_core.model_api import where

from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.indexy_zamestnani import (
    INDEXY_ZAMESTNANI,
)
from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.je_stejny_zamestnavatel import (
    je_stejny_zamestnavatel,
)


def spolecny_zaklad_dane_pro_zalohu(osoba, period, index):
    """Společný základ daně pro zálohu u zaměstnavatele daného zaměstnání.

    Úhrn všech příjmů u téhož zaměstnavatele, které nejsou samostatným základem
    daně. Dohody a pracovní poměr se tady sčítají dohromady.

    Nenulový je jen u prvního zaměstnání u daného zaměstnavatele, aby se při více
    zaměstnáních u téhož zaměstnavatele nezapočítal vícekrát.
    """
    zaklad = 0.0
    for jiny_index in INDEXY_ZAMESTNANI:
        je_samostatnym_zakladem = osoba(
            f"je_prijem_ze_zamestnani_{jiny_index}_samostatnym_zakladem_dane", period
        )
        je_zapocitatelny = (
            je_stejny_zamestnavatel(osoba, period, index, jiny_index)
            & ~je_samostatnym_zakladem
        )

        zaklad = zaklad + where(
            je_zapocitatelny,
            osoba(f"hruby_prijem_ze_zamestnani_{jiny_index}", period),
            0,
        )

    je_prvni_u_daneho_zamestnavatele = osoba(
        f"je_zamestnani_{index}_prvni_u_daneho_zamestnavatele", period
    )

    return where(je_prvni_u_daneho_zamestnavatele, zaklad, 0.0)
