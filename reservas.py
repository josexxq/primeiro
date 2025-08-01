class SistemaReservas:
    def __init__(self):
        self.reservas = {}

    def adicionar_reserva(self, sala, data, horario):
        chave = (sala, data, horario)
        if chave in self.reservas:
            print(f"A Sala {sala} já está reservada para {data} às {horario}.")
        else:
            self.reservas[chave] = True
            print(f"Reserva feita com sucesso para a Sala {sala} em {data} às {horario}.")

    def remover_reserva(self, sala, data, horario):
        chave = (sala, data, horario)
        if chave in self.reservas:
            del self.reservas[chave]
            print(f"Reserva da Sala {sala} em {data} às {horario} removida com sucesso.")
        else:
            print(f"Não há reserva encontrada para a Sala {sala} em {data} às {horario}.")

    def consultar_disponibilidade(self, sala, data, horario):
        chave = (sala, data, horario)
        if chave in self.reservas:
            print(f"A Sala {sala} já está reservada para {data} às {horario}.")
        else:
            print(f"A Sala {sala} está disponível para {data} às {horario}.")

        

   
