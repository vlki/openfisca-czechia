import numpy as np


def zaloha_ze_samostatneho_zakladu(zaklad, period, parameters):
    """Záloha na daň ze samostatného základu daně podle § 6 odst. 4 zákona
    č. 586/1992 Sb. o daních z příjmů.

    Základ i záloha se podle § 6 odst. 18 zaokrouhlují na celé koruny nahoru.
    Vyšší sazba se nikdy neuplatní, protože příjmy jsou pod hranicemi pro účast
    na nemocenském pojištění.
    """
    zakladni_sazba = parameters(period).dpfo.sazby.zakladni_sazba

    # Před zaokrouhlením nahoru děláme round na 2 desetinná místa, aby se
    # odstranily artefakty po násobení Python float čísel.
    zaklad_po_zaokrouhleni = np.ceil(np.round(zaklad, decimals=2))

    return np.ceil(np.round(zaklad_po_zaokrouhleni * zakladni_sazba, decimals=2))
