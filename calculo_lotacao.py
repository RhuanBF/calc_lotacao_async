import asyncio
import random as rd

class Onibus:
    def __init__(self, capacidade_maxima: int = 70, valor_inicial: int = 0) -> None:
        self.max_capac: int = capacidade_maxima
        self.atual_capac: int = max(0, min(valor_inicial, self.max_capac))

    def entrou_passageiro(self, valor: int) -> int:
        qtd = abs(valor)
        if self.atual_capac + qtd > self.max_capac:
            entraram = self.max_capac - self.atual_capac
            excesso = qtd - entraram
            self.atual_capac = self.max_capac
            print(
                f"Onibus Lotado! "
                f"Atual: {self.atual_capac}/{self.max_capac} | "
                f"Tentou entrar: {qtd} | "
                f"Entraram para completar: {entraram} | "
                f"Excesso (não entrou): {excesso}"
            )
        else:
            self.atual_capac += qtd
        return self.atual_capac

    def saiu_passageiro(self, valor: int) -> int:
        qtd = abs(valor)
        self.atual_capac = max(0, self.atual_capac - qtd)
        return self.atual_capac

class Fila:
    def __init__(self, valores: list[int] | None = None) -> None:
        self.valores: list[int] = list(valores) if valores is not None else []

    def adicionar(self, valor: int) -> None:
        self.valores.append(valor)

    def esta_vazia(self) -> bool:
        return len(self.valores) == 0

class Lotacao:
    def __init__(self, onibus: Onibus) -> None:
        self.fila = Fila()
        self.onibus = onibus

    def atualizar_fila(self, valor: int) -> None:
        self.fila.adicionar(valor)

    def calcular_lotacao(self) -> int:
        if self.fila.esta_vazia():
            return self.onibus.atual_capac

        for qtd in self.fila.valores:
            if qtd > 0:
                self.onibus.entrou_passageiro(qtd)
            elif qtd < 0:
                self.onibus.saiu_passageiro(qtd)

        self.fila.valores.clear()
        return self.onibus.atual_capac

async def ler_camera(nome: str) -> int:
    await asyncio.sleep(0.1)
    if "camera_um" in nome:
        return rd.randint(10, 20)
    return rd.randint(-8, -1)

async def main(intervalo_segundos: float = 2.0) -> None:
    onibus_urbano = Onibus(capacidade_maxima=70)
    vl_lotacao = Lotacao(onibus=onibus_urbano)

    try:
        while True:
            leituras = await asyncio.gather(
                ler_camera("camera_um"),
                ler_camera("camera_dois"),
                ler_camera("camera_tres"),
            )

            for qtd in leituras:
                vl_lotacao.atualizar_fila(qtd)

            total = vl_lotacao.calcular_lotacao()
            print(
                f"Dados das cameras={leituras} | "
                f"Lotação atual: {total}/{onibus_urbano.max_capac}"
            )
            await asyncio.sleep(intervalo_segundos)
    except asyncio.CancelledError:
        print("\nInterrupção")

if __name__ == "__main__":
    try:
        asyncio.run(main(intervalo_segundos=2.0))
    except KeyboardInterrupt:
        print("\nEncerrado.")
