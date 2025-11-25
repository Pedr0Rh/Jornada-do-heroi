
#NÍVEL BÁSICO — Questões 1 a 10


# Questão 7 — Arma
class Arma:
    def __init__(self, nome, dano):
        self.nome = nome
        self.dano = dano


# Questão 8 — Poção
class Pocao:
    def __init__(self, nome, cura):
        self.nome = nome
        self.cura = cura


# Questão 1, 2, 3 — Personagens básicos
class Guerreiro:
    def __init__(self, nome, vida, forca):
        self.nome = nome
        self.vida = vida
        self.forca = forca
        self.arma = None

    # Questão 5 — Status
    def __str__(self):
        arma = self.arma.nome if self.arma else "Nenhuma"
        return f"[Guerreiro] {self.nome} | Vida: {self.vida} | Força: {self.forca} | Arma: {arma}"

    # Questão 9 — Equipar arma
    def equipar_arma(self, arma):
        self.arma = arma

    # Questão 6 + 10 — Atacar com arma
    def atacar(self, alvo=None):
        dano = self.forca + (self.arma.dano if self.arma else 0)
        print(f"{self.nome} atacou causando {dano} de dano!")
        if alvo:
            alvo.receber_dano(dano)


class Mago:
    def __init__(self, nome, vida, forca, poder_magico):
        self.nome = nome
        self.vida = vida
        self.forca = forca
        self.poder_magico = poder_magico


class Arqueiro:
    def __init__(self, nome, vida, forca, precisao):
        self.nome = nome
        self.vida = vida
        self.forca = forca
        self.precisao = precisao


# Questão 4 — Monstro + Goblin
class Monstro:
    def __init__(self, nome, vida, dano):
        self.nome = nome
        self.vida = vida
        self.dano = dano

    def __str__(self):
        return f"[Monstro] {self.nome} | Vida: {self.vida} | Dano: {self.dano}"

    # Questão 13 — Receber dano
    def receber_dano(self, valor):
        self.vida -= valor
        if self.vida < 0:
            self.vida = 0


goblin_padrao = Monstro("Goblin", 30, 5)



# NÍVEL INTERMEDIÁRIO — Questões 11 a 20


# Questão 11 — Classe base Personagem
class Personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self._vida = vida
        self.vida_max = vida
        self.ataque = ataque
        self.inventario = Inventario()  # Questão 16
        self.arma = None

    # Questão 12 — Segurança da vida
    @property
    def vida(self):
        return self._vida

    @vida.setter
    def vida(self, valor):
        if valor < 0:
            valor = 0
        if valor > self.vida_max:
            valor = self.vida_max
        self._vida = valor

    # Questão 13 — Receber dano
    def receber_dano(self, valor):
        self.vida -= valor

    # Questão 20 — Está vivo?
    def esta_vivo(self):
        return self.vida > 0

    # Questão 9 — Equipar arma
    def equipar_arma(self, arma):
        self.arma = arma

    # Questão 14 — Atacar alvo
    def atacar(self, alvo):
        dano = self.ataque
        if self.arma:
            dano += self.arma.dano
        print(f"{self.nome} atacou {alvo.nome} causando {dano} de dano!")
        alvo.receber_dano(dano)

    def usar_pocao(self, nome_pocao):
        item = self.inventario.buscar(nome_pocao)
        if item and isinstance(item, Pocao):
            self.vida += item.cura
            print(f"{self.nome} usou {item.nome} e recuperou {item.cura} de vida.")
            self.inventario.remover(item)
        else:
            print("Poção não encontrada!")


# Questão 15 — Inventário
class Inventario:
    def __init__(self):
        self.itens = []

    def adicionar(self, item):
        self.itens.append(item)

    def remover(self, item):
        self.itens.remove(item)

    def buscar(self, nome):
        for i in self.itens:
            if i.nome == nome:
                return i
        return None


# Questão 19 — Fábrica de Goblins
def criar_goblin():
    return Monstro("Goblin", 30, 5)



# NÍVEL AVANÇADO — Questões 21 a 30

# Questão 21 — Molde de Habilidade
class Habilidade:
    def usar(self, usuario, alvo):
        raise NotImplementedError("Habilidade deve implementar o método usar().")


# Questão 22 — Duas habilidades
class AtaqueForte(Habilidade):
    def usar(self, usuario, alvo):
        dano = usuario.ataque * 2
        print(f"{usuario.nome} usou ATAQUE FORTE causando {dano} de dano!")
        alvo.receber_dano(dano)


class BolaDeFogo(Habilidade):
    def usar(self, usuario, alvo):
        dano = usuario.ataque + 20
        print(f"{usuario.nome} lançou BOLA DE FOGO causando {dano} de dano!")
        alvo.receber_dano(dano)


# Questão 24 — Dado
class Dado:
    @staticmethod
    def rolar(maximo):
        from random import randint
        return randint(1, maximo)


# Questão 25 — Ataque com aleatoriedade
class PersonagemAvancado(Personagem):
    def atacar(self, alvo):
        variacao = Dado.rolar(6) - 3  # -3 a +3
        dano = self.ataque + variacao
        if self.arma:
            dano += self.arma.dano
        print(f"{self.nome} atacou com variação e causou {dano} de dano!")
        alvo.receber_dano(dano)


# Questão 26 — Orc com crítico
class Orc(Monstro):
    def atacar(self, alvo):
        from random import randint
        dano = self.dano
        if randint(1, 5) == 1:  # 20% de chance de crítico
            dano *= 2
            print(f"O Orc acertou um GOLPE CRÍTICO de {dano}!")
        else:
            print(f"O Orc atacou causando {dano} de dano!")
        alvo.receber_dano(dano)


# Questão 27 — Gerenciador de Batalha
class Batalha:
    def __init__(self, combatente1, combatente2):
        self.c1 = combatente1
        self.c2 = combatente2

    # Questão 28 — Sistema de turnos
    def iniciar(self):
        turno = 1
        while self.c1.esta_vivo() and self.c2.esta_vivo():
            print(f"\n----- TURNO {turno} -----")
            self.c1.atacar(self.c2)
            if not self.c2.esta_vivo():
                break
            self.c2.atacar(self.c1)
            turno += 1

        # Questão 29 — Vencedor
        if self.c1.esta_vivo():
            print(f"\n{self.c1.nome} venceu a batalha!")
        else:
            print(f"\n{self.c2.nome} venceu a batalha!")


# Questão 30 — Batalha em equipe
class BatalhaEmEquipe:
    def __init__(self, equipe1, equipe2):
        self.e1 = equipe1
        self.e2 = equipe2

    def iniciar(self):
        turno = 1
        while self.time_vivo(self.e1) and self.time_vivo(self.e2):
            print(f"\n==== TURNO {turno} ====")
            atacante = self.get_vivo(self.e1)
            defensor = self.get_vivo(self.e2)
            atacante.atacar(defensor)

            if not self.time_vivo(self.e2):
                break

            atacante2 = self.get_vivo(self.e2)
            defensor2 = self.get_vivo(self.e1)
            atacante2.atacar(defensor2)

            turno += 1

        if self.time_vivo(self.e1):
            print("\nEquipe 1 venceu!")
        else:
            print("\nEquipe 2 venceu!")

    def get_vivo(self, equipe):
        for p in equipe:
            if p.esta_vivo():
                return p
        return None

    def time_vivo(self, equipe):
        return any(p.esta_vivo() for p in equipe)


# teste

if __name__ == "__main__":
    g1 = Personagem("Arthas", 100, 15)
    g2 = Personagem("Goblin Chefe", 80, 12)
    batalha = Batalha(g1, g2)
    batalha.iniciar()
