from openfisca_core.model_api import select

from openfisca_czechia.variables.pracovni_prijmy_osob.zamestnani_sdilena_logika.typ_pracovni_smlouvy import (
    TypPracovniSmlouvy,
)


def je_prijem_samostatnym_zakladem_dane(osoba, period, parameters, index):
    """Zda je příjem ze zaměstnání samostatným základem pro výpočet zálohy na daň,
    případně dříve pro výpočet srážkové daně.

    Podle § 6 odst. 4 zákona o daních z příjmů je příjem samostatným základem pro
    výpočet zálohy či srážkové daně, pokud zaměstnanec u tohoto plátce neučinil
    prohlášení k dani a zároveň úhrnná výše příjmů u téhož plátce za kalendářní
    měsíc nedosáhne částky rozhodné pro účast na nemocenském pojištění.
    """
    hruby_prijem = osoba(f"hruby_prijem_ze_zamestnani_{index}", period)
    typ_pracovni_smlouvy = osoba(f"typ_pracovni_smlouvy_zamestnani_{index}", period)
    je_podepsane_prohlaseni = osoba(
        f"je_podepsane_prohlaseni_k_dani_u_zamestnani_{index}", period
    )

    uhrn_prijmu_z_dpp = osoba(
        f"uhrn_prijmu_z_dpp_u_stejneho_zamestnavatele_zamestnani_{index}", period
    )
    uhrn_prijmu_z_dpc = osoba(
        f"uhrn_prijmu_z_dpc_u_stejneho_zamestnavatele_zamestnani_{index}", period
    )

    hranice_u_dpp = parameters(
        period
    ).socialni_pojisteni.hranice_u_dpp_pro_povinnost_odvodu
    hranice_u_dpc = parameters(
        period
    ).socialni_pojisteni.hranice_u_dpc_pro_povinnost_odvodu

    je_uhrn_pod_hranici = select(
        [
            typ_pracovni_smlouvy == TypPracovniSmlouvy.dpp,
            typ_pracovni_smlouvy == TypPracovniSmlouvy.dpc,
        ],
        [
            uhrn_prijmu_z_dpp < hranice_u_dpp,
            uhrn_prijmu_z_dpc < hranice_u_dpc,
        ],
        # u HPP aktuálně samostatný základ daně nikdy neaplikujeme
        default=False,
    )

    return (hruby_prijem > 0) & ~je_podepsane_prohlaseni & je_uhrn_pod_hranici
