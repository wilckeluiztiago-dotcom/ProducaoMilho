class AmbienteSolo:
    """
    Módulo 10: Solo.
    """
    def classificar_aptidao(self, teor_argila):
        if teor_argila > 35:
            return "Alta Aptidão (Argiloso)"
        elif 15 <= teor_argila <= 35:
            return "Média Aptidão (Misto)"
        else:
            return "Baixa Aptidão (Arenoso)"

    def fator_correcao_produtividade(self, tipo_solo):
        mapa = {
            "Alta Aptidão (Argiloso)": 1.0,
            "Média Aptidão (Misto)": 0.85,
            "Baixa Aptidão (Arenoso)": 0.65
        }
        return mapa.get(tipo_solo, 0.70)
