# relogio.py
class HoraInvalida(Exception):
    """Exceção levantada para horas inválidas."""

def __init__(self, horas):
    self.hora = horas
    super().__init__ (f"Horas inválidas: {horas}.")


class MinutoInvalido(Exception):
    """Exceção levantada para minutos inválidos."""

def __init__(self, minutos):
    self.minutos = minutos
    super().__init__(f"Minutos inválidos: {minutos}.")
    

class SegundoInvalido(Exception):
    """Exceção levantada para segundos inválidos."""

def __init__(self, segundos):
    self.segundo = segundos
    super().__init__(f"Segundos inválidos: {segundos}.")


class Relogio:
    """
    Classe que implementa o armazenamento e manipulação de horários.

    Se for instanciada com valores inválidos, levanta uma exceção específica.
    """
    def __init__(self, horas, minutos, segundos):
        Relogio.validar_hora(horas, minutos, segundos)
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos

    def __str__(self):
        """Retorna a hora no formato HH:MM:SS"""
        return f"{self.horas:02d}:{self.minutos:02d}:{self.segundos:02d}"

    @staticmethod
    def validar_hora(horas, minutos, segundos):
        """
        Valida se o horário é possível. Levanta exceções específicas para casos inválidos.

        :param horas: int - Horas do horário.
        :param minutos: int - Minutos do horário.
        :param segundos: int - Segundos do horário.

        :raises HoraInvalida: Se a hora é inválida (não inteiro ou fora de 0-23).
        :raises MinutoInvalido: Se o minuto é inválido (não inteiro ou fora de 0-59).
        :raises SegundoInvalido: Se o segundo é inválido (não inteiro ou fora de 0-59).
        """

    def tick(self):
        """Avança o relógio em um segundo."""