class AmbienteTemperatura:
    """
    Módulo 9: Temperatura e GDD.
    """
    def calcular_gdd(self, t_max, t_min, t_base=10):
        """
        Growing Degree Days.
        """
        media = (t_max + t_min) / 2
        gdd = max(media - t_base, 0)
        return gdd

    def estimar_gdd_safra(self, temp_media_safra, dias_safra=120):
        # Estimativa grosseira usando média
        gdd_acumulado = max(temp_media_safra - 10, 0) * dias_safra
        return gdd_acumulado
