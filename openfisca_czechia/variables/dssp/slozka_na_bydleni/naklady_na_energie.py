from openfisca_core.model_api import select, where
from openfisca_core.periods import MONTH
from openfisca_core.variables import Variable

from openfisca_czechia.entities import Domacnost


class dssp_naklady_na_energie(Variable):
    value_type = float
    entity = Domacnost
    definition_period = MONTH
    label = "Náklady domácnosti na energie pro účely DSSP"

    def formula(domacnost, period, parameters):
        naklady_na_energie = domacnost("naklady_na_energie", period)
        vyuziva_domacnost_tuha_paliva = domacnost(
            "vyuziva_domacnost_tuha_paliva", period
        )

        vsechny_osoby_zranitelne = domacnost(
            "dssp_jsou_vsechny_osoby_v_domacnosti_zranitelne", period
        )

        parametry_slozky = parameters(period).dssp.slozka_na_bydleni

        rozhodny_prijem = domacnost("dssp_rozhodny_prijem", period)
        hranice_rozhodneho_prijmu_pro_tuha_paliva = (
            parametry_slozky.nasobek_zivotniho_minima_jako_hranice_rozhodneho_prijmu_pro_tuha_paliva
            * domacnost("zivotni_minimum_domacnosti", period)
        )
        rozhodny_prijem_pod_hranici_pro_tuha_paliva = (
            rozhodny_prijem < hranice_rozhodneho_prijmu_pro_tuha_paliva
        )

        pocet_osob = domacnost(
            "dssp_pocet_osob_v_domacnosti_pro_vypocet_nakladu_na_bydleni", period
        )
        klic_velikosti_domacnosti = select(
            [
                pocet_osob <= 1,
                pocet_osob == 2,  # noqa: PLR2004
                pocet_osob == 3,  # noqa: PLR2004
                pocet_osob == 4,  # noqa: PLR2004
                pocet_osob >= 5,  # noqa: PLR2004
            ],
            [
                "jednoclenna_domacnost",
                "dvouclenna_domacnost",
                "triclenna_domacnost",
                "ctyrclenna_domacnost",
                "peti_nebo_viceclenna_domacnost",
            ],
            default="",
        )

        naklady_na_energie_tuha_paliva = (
            parametry_slozky.naklady_na_energie_spojene_s_uzivanim_tuhych_paliv[
                klic_velikosti_domacnosti
            ]
        )

        # Jsou-li zranitelní všichni členové domácnosti, částka se násobí
        # (§ 26 odst. 5 zákona 151/2025 Sb.)
        naklady_na_energie_tuha_paliva = naklady_na_energie_tuha_paliva * where(
            vsechny_osoby_zranitelne,
            parametry_slozky.naklady_na_energie_spojene_s_uzivanim_tuhych_paliv_pro_zranitelne,
            1,
        )

        naklady_na_energie_vcetne_tuhych_paliv = where(
            vyuziva_domacnost_tuha_paliva & rozhodny_prijem_pod_hranici_pro_tuha_paliva,
            naklady_na_energie + naklady_na_energie_tuha_paliva,
            naklady_na_energie,
        )

        return where(pocet_osob == 0, 0, naklady_na_energie_vcetne_tuhych_paliv)
