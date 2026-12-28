from openfisca_core.model_api import max_, where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Osoba


class zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_po_slevach(
    Variable
):
    value_type = float
    entity = Osoba
    definition_period = MONTH
    label = "Záloha na daň z příjmu osoby u zaměstnavatele s podepsaným prohlášením k dani po uplatnění slev"

    def formula(osoba, period, parameters):
        zaloha_pred_slevami = osoba(
            "zaloha_na_dan_z_prijmu_osoby_u_zamestnavatele_s_podepsanym_prohlasenim_pred_slevami",
            period,
        )

        sleva_na_poplatnika = osoba("sleva_na_poplatnika", period)
        sleva_na_invaliditu = osoba("sleva_na_invaliditu", period)
        sleva_na_prukaz_ztpp = osoba("sleva_na_prukaz_ztpp", period)
        sleva_na_studenta = osoba("sleva_na_studenta", period)
        danove_zvyhodneni_na_vyzivovane_deti = osoba(
            "danove_zvyhodneni_na_vyzivovane_deti", period
        )

        zaloha_po_slevach = max_(
            zaloha_pred_slevami
            - sleva_na_poplatnika
            - sleva_na_invaliditu
            - sleva_na_prukaz_ztpp
            - sleva_na_studenta,
            0,
        )

        zaloha = zaloha_po_slevach - danove_zvyhodneni_na_vyzivovane_deti

        # Měsíční daňový bonus se podle § 35d odst. 4 vyplatí, jen činí-li aspoň
        # 50 Kč. Pod touto hranicí se záloha nesnižuje pod nulu.
        minimalni_mesicni_danovy_bonus = parameters(
            period
        ).dpfo.minimalni_mesicni_danovy_bonus

        return where(-zaloha < minimalni_mesicni_danovy_bonus, max_(zaloha, 0), zaloha)
