from base_conhecimento import BaseConhecimento
from motor_inferencia import MotorInferencia


class SistemaEspecialista:

    def __init__(self):

        self.base = BaseConhecimento()
        self.motor = MotorInferencia(self.base)

    def analisar(self, fatos):

        resultados = self.motor.inferir(fatos)

        prioridade = {
            "Operação Proibida": 4,
            "Alto Risco": 3,
            "Atenção": 2,
            "Operação Segura": 1
        }

        classificacao_final = "Operação Segura"

        for r in resultados:

            if prioridade[r["conclusao"]] > prioridade[classificacao_final]:
                classificacao_final = r["conclusao"]

        return classificacao_final, resultados