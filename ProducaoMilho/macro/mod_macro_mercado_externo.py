class MacroMercadoExterno:
    """
    Módulo 7: Mercado Externo (CBOT).
    """
    def paridade_exportacao(self, cbot_bushel_cents, premio_porto, cambio):
        """
        Calcula paridade de exportação aproximada.
        Base: 1 bushel de milho = 25.4 kg
        Saca = 60kg
        """
        # cents/bushel -> USD/ton
        # 1 bushel = 0.0254 ton
        # USD/ton = cents / 100 / 0.0254
        usd_ton = cbot_bushel_cents / 100 / 0.0254
        brl_ton = (usd_ton + premio_porto) * cambio
        brl_saca = brl_ton * 0.060
        return brl_saca
