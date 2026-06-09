class Computador:
    def __init__(self):
        self.processador = None
        self.ram = None
        self.armazenamento = None
        self.placa_de_video = None
        self.sistema_operacional = None

    def __str__(self):
        return (
            f"Processador: {self.processador}\n"
            f"RAM: {self.ram}\n"
            f"Armazenamento: {self.armazenamento}\n"
            f"Placa de vídeo: {self.placa_de_video or 'N/A'}\n"
            f"Sistema operacional: {self.sistema_operacional or 'N/A'}"
        )


class ComputadorBuilder:
    def __init__(self):
        self._computador = Computador()

    def set_processador(self, processador):
        self._computador.processador = processador
        return self

    def set_ram(self, ram):
        self._computador.ram = ram
        return self

    def set_armazenamento(self, armazenamento):
        self._computador.armazenamento = armazenamento
        return self

    def set_placa_de_video(self, placa_de_video):
        self._computador.placa_de_video = placa_de_video
        return self

    def set_sistema_operacional(self, sistema_operacional):
        self._computador.sistema_operacional = sistema_operacional
        return self

    def build(self):
        computador = self._computador
        self._computador = Computador()
        return computador


if __name__ == "__main__":
    builder = ComputadorBuilder()

    computador_basico = (
        builder
        .set_processador("Intel Core i5")
        .set_ram("8GB")
        .set_armazenamento("256GB SSD")
        .build()
    )

    computador_gamer = (
        builder
        .set_processador("Intel Core i9")
        .set_ram("32GB")
        .set_armazenamento("1TB SSD")
        .set_placa_de_video("NVIDIA RTX 4070")
        .build()
    )

    print("=== Computador Básico ===")
    print(computador_basico)
    print()
    print("=== Computador Gamer ===")
    print(computador_gamer)