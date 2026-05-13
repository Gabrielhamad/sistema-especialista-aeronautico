from sympy import symbols, And, Or, Not


class Regra:
    """
    Classe responsável por representar uma regra de produção.
    """

    def __init__(self, nome, condicao, conclusao, risco, explicacao):
        self.nome = nome
        self.condicao = condicao
        self.conclusao = conclusao
        self.risco = risco
        self.explicacao = explicacao

    def avaliar(self, fatos):
        """
        Avalia a regra baseado nos fatos recebidos.
        """

        try:
            return bool(self.condicao.subs(fatos))
        except Exception:
            return False