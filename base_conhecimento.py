from sympy import symbols, And, Or, Not
from regras import Regra


class BaseConhecimento:

    def __init__(self):

        # Variáveis simbólicas
        self.vento_forte = symbols('vento_forte')
        self.chuva_intensa = symbols('chuva_intensa')
        self.baixa_visibilidade = symbols('baixa_visibilidade')
        self.pista_molhada = symbols('pista_molhada')
        self.neblina = symbols('neblina')
        self.objetos_pista = symbols('objetos_pista')
        self.falha_iluminacao = symbols('falha_iluminacao')
        self.temperatura_extrema = symbols('temperatura_extrema')
        self.freio_comprometido = symbols('freio_comprometido')
        self.trafego_intenso = symbols('trafego_intenso')
        self.pista_escorregadia = symbols('pista_escorregadia')
        self.manutencao_pendente = symbols('manutencao_pendente')

        self.regras = []

        self.criar_regras()

    def criar_regras(self):

        # REGRA 1
        self.regras.append(
            Regra(
                nome="Operação Proibida por vento e pista molhada",
                condicao=And(
                    self.vento_forte,
                    self.pista_molhada
                ),
                conclusao="Operação Proibida",
                risco="CRÍTICO",
                explicacao="""
                Vento forte combinado com pista molhada aumenta
                drasticamente o risco de derrapagem e perda de controle.
                """
            )
        )

        # REGRA 2
        self.regras.append(
            Regra(
                nome="Pouso proibido por baixa visibilidade",
                condicao=And(
                    self.baixa_visibilidade,
                    self.neblina
                ),
                conclusao="Operação Proibida",
                risco="CRÍTICO",
                explicacao="""
                Baixa visibilidade associada à neblina
                impossibilita procedimentos seguros de pouso.
                """
            )
        )

        # REGRA 3
        self.regras.append(
            Regra(
                nome="Alto risco por chuva e pista escorregadia",
                condicao=And(
                    self.chuva_intensa,
                    self.pista_escorregadia
                ),
                conclusao="Alto Risco",
                risco="ALTO",
                explicacao="""
                Chuvas intensas elevam significativamente
                o risco de aquaplanagem.
                """
            )
        )

        # REGRA 4
        self.regras.append(
            Regra(
                nome="Operação proibida por objetos na pista",
                condicao=self.objetos_pista,
                conclusao="Operação Proibida",
                risco="CRÍTICO",
                explicacao="""
                Objetos na pista representam risco imediato
                para pousos e decolagens.
                """
            )
        )

        # REGRA 5
        self.regras.append(
            Regra(
                nome="Atenção para tráfego intenso",
                condicao=self.trafego_intenso,
                conclusao="Atenção",
                risco="MODERADO",
                explicacao="""
                Tráfego intenso aumenta o risco operacional
                e exige monitoramento adicional.
                """
            )
        )

        # REGRA 6
        self.regras.append(
            Regra(
                nome="Alto risco por falha de iluminação",
                condicao=And(
                    self.falha_iluminacao,
                    Or(
                        self.neblina,
                        self.baixa_visibilidade
                    )
                ),
                conclusao="Alto Risco",
                risco="ALTO",
                explicacao="""
                Falhas no sistema de iluminação reduzem
                drasticamente a segurança operacional.
                """
            )
        )

        # REGRA 7
        self.regras.append(
            Regra(
                nome="Alto risco por freio comprometido",
                condicao=And(
                    self.freio_comprometido,
                    self.pista_molhada
                ),
                conclusao="Alto Risco",
                risco="ALTO",
                explicacao="""
                Freios comprometidos em pista molhada
                aumentam a distância de frenagem.
                """
            )
        )

        # REGRA 8
        self.regras.append(
            Regra(
                nome="Atenção para temperatura extrema",
                condicao=self.temperatura_extrema,
                conclusao="Atenção",
                risco="MODERADO",
                explicacao="""
                Temperaturas extremas afetam desempenho
                da aeronave e da pista.
                """
            )
        )

        # REGRA 9
        self.regras.append(
            Regra(
                nome="Operação proibida por múltiplos fatores críticos",
                condicao=And(
                    self.chuva_intensa,
                    self.vento_forte,
                    self.baixa_visibilidade
                ),
                conclusao="Operação Proibida",
                risco="CRÍTICO",
                explicacao="""
                A combinação simultânea de fatores críticos
                torna a operação insegura.
                """
            )
        )

        # REGRA 10
        self.regras.append(
            Regra(
                nome="Alto risco por manutenção pendente",
                condicao=And(
                    self.manutencao_pendente,
                    Or(
                        self.pista_molhada,
                        self.pista_escorregadia
                    )
                ),
                conclusao="Alto Risco",
                risco="ALTO",
                explicacao="""
                Manutenção pendente associada a condições
                adversas aumenta o risco operacional.
                """
            )
        )

        # REGRA 11
        self.regras.append(
            Regra(
                nome="Operação segura",
                condicao=And(
                    Not(self.vento_forte),
                    Not(self.chuva_intensa),
                    Not(self.baixa_visibilidade),
                    Not(self.objetos_pista),
                    Not(self.pista_escorregadia)
                ),
                conclusao="Operação Segura",
                risco="BAIXO",
                explicacao="""
                Nenhum fator crítico identificado.
                """
            )
        )