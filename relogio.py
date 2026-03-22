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
    """ Classe que implementa o armazenamento e manipulação de horários. """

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
        """ Validação das Horas, Minutos e Segundos. """

        #Valição das Horas
        if not isinstance(horas, int) or horas < 0 or horas > 23:
            raise HoraInvalida(horas)
        
        # Validação dos Minutos
        if not isinstance(minutos, int) or minutos < 0 or minutos > 59:
            raise MinutoInvalido(minutos)
        
        # Validação dos Segundos
        if not isinstance(segundos, int) or segundos < 0 or segundos > 59:
            raise SegundoInvalido(segundos)

    def tick(self):
        """Avança o relógio em um segundo. E logo, atualiza os minutos e horas se necessário."""

        self.segundos += 1

        if self.segundos >= 60:
            self.segundos = 0
            self.minutos += 1
            
            if self.minutos >= 60:
                self.minutos = 0
                self.horas += 1

                if self.horas >= 24:
                    self.horas = 0