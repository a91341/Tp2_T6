# relogio.py
class HoraInvalida(Exception):
    """Exceção levantada para horas inválidas."""

    def __init__(self, hora):
        if not isinstance (hora, int):
            super().__init__ (f"Hora inválida: {hora!r}. A hora deve ser um número inteiro.")
        else: 
            super().__init__ (f"Hora inválida: {hora}. A hora deve estar entre 0 e 23. ")



class MinutoInvalido(Exception):
    """Exceção levantada para minutos inválidos."""

    def __init__(self, minuto):
        if not isinstance (minuto, int):
            super().__init__ (f"Minuto inválido: {minuto!r}. O minuto deve ser um número inteiro.")
        else:
            super().__init__ (f"Minuto inválido: {minuto}. O minuto deve estar entre 0 e 59.")
    

class SegundoInvalido(Exception):
    """Exceção levantada para segundos inválidos."""

    def __init__(self, segundo):
        if not isinstance (segundo, int):
            super().__init__ (f"Segundo inválido: {segundo!r}. O segundo deve ser um número inteiro.")
        else: 
            super().__init__ (f"Segundo inválido: {segundo}. O segundo deve estar entre 0 e 59.")


class Relogio:
    """ Classe que implementa o armazenamento e manipulação de horários. """

    def __init__(self, hora, minuto, segundo):
        Relogio.validar_hora(hora, minuto, segundo)
        self.hora = hora
        self.minuto = minuto
        self.segundo = segundo

    def __str__(self):
        """Retorna a hora no formato HH:MM:SS"""
        return f"{self.hora:02d}:{self.minuto:02d}:{self.segundo:02d}"

    @staticmethod
    def validar_hora(hora, minuto, segundo):
        """ Validação das Horas, Minutos e Segundos. """

        #Valição das Horas
        if not isinstance(hora, int) or hora < 0 or hora > 23:
            raise HoraInvalida(hora)
        
        # Validação dos Minutos
        if not isinstance(minuto, int) or minuto < 0 or minuto > 59:
            raise MinutoInvalido(minuto)
        
        # Validação dos Segundos
        if not isinstance(segundo, int) or segundo < 0 or segundo > 59:
            raise SegundoInvalido(segundo)

    def tick(self):
        """Avança o relógio em um segundo. E logo, atualiza os minutos e horas se necessário."""

        self.segundo += 1

        if self.segundo >= 60:
            self.segundo = 0
            self.minuto += 1
            
            if self.minuto >= 60:
                self.minuto = 0
                self.hora += 1

                if self.hora >= 24:
                    self.hora = 0

    @property
    def formato_12h(self):
        """Valida e devolde o horário em formato de 12h."""
        if self.hora == 0:
            hora = 12 
            periodo = "AM"
        elif self.hora < 12 :
            hora = self.hora
            periodo = "AM"
        elif self.hora == 12:
            hora = 12
            periodo = "PM"
        else:
            hora = self.hora - 12
            periodo = "PM"        

        return f"{hora:02d}:{self.minuto:02d}:{self.segundo:02d} {periodo}"
    
    def formato(self, tipo="24h"):
        """Permite devolver ambos formatos."""
        if tipo == "12h":
            return self.formato_12h()
        return str(self)