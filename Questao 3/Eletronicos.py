class Eletronico:
    def __init__(self):
        self._ligado = False

    def ligar(self):
        if not self._ligado:
            self._ligado = True
        print("Eletrônico ligado")

    def desligar(self):
        if self.ligado:
            self._ligado = False
        print("Eletrônico desligado")

    def get_ligado(self):
        return self._ligado

class Tablet(Eletronico):
    def __init__(self):
        super().__init__()
        self.__volume = 0

    def aumentar_volume(self):
        if not self.get_ligado():
            self.ligar()
        if (self.__volume < 10):
            self.__volume += 1
        print("Volume: ", self.__volume)

    def diminuir_volume(self):
        if not self.get_ligado():
            self.ligar()
        if (self.__volume > 0):
            self.__volume -= 1
        print("Volume: ", self.__volume)

    def get_volume(self):
        return self.__volume