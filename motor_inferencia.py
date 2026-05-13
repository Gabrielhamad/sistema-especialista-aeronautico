class MotorInferencia:

    def __init__(self, base_conhecimento):
        self.base = base_conhecimento

    def inferir(self, fatos):

        resultados = []

        for regra in self.base.regras:

            if regra.avaliar(fatos):

                resultados.append({
                    "regra": regra.nome,
                    "conclusao": regra.conclusao,
                    "risco": regra.risco,
                    "explicacao": regra.explicacao
                })

        return resultados