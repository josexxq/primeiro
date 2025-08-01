from PyQt5.QtWidgets import QApplication, QWidget ,QPushButton , QLabel, QVBoxLayout,QInputDialog,QMessageBox
from reservas import SistemaReservas
import sys 
import builtins
from unittest.mock import patch

class TelaPrincipal(QWidget): 
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Reservas")
        self.resize(300,300)


        self.sistema= SistemaReservas()

        botao_adicionar=QPushButton("Adicionar Reserva")
        botao_remover=QPushButton("Remover Reserva")
        botao_consultar=QPushButton("Consultar Reserva")
        botao_sair=QPushButton("Sair")

        layout=QVBoxLayout(self)
        layout.addWidget(botao_adicionar)
        layout.addWidget(botao_remover)
        layout.addWidget(botao_consultar)
        layout.addWidget(botao_sair)

        botao_sair.clicked.connect(self.close)
        botao_adicionar.clicked.connect(self.adicionar)
        botao_remover.clicked.connect(self.remover)
        botao_consultar.clicked.connect(self.consultar)


    def adicionar(self):
        sala,ok2 = QInputDialog.getText(self,"Adicionar", "Digite a sala escolhida")
        data,ok = QInputDialog.getText(self,"Adicionar", "Digite o data da reserva no formato DD/MM/AAAA")
        horario,ok = QInputDialog.getText(self,"Adicionar", "Digite o horario da consulta no formato HH:MM")
        if(not(ok and data)):
            if(not(ok and horario)):
                return
        if(not(ok2 and sala)):
            return
        with patch('builtins', side_effect=[ sala.lower()]):
            resultado = self.sistema.adicionar_reserva()
            QMessageBox.information(self, "Resultado", resultado)
        

    def remover(self):
        sala,ok2 = QInputDialog.getText(self,"Adicionar", "Digite a sala escolhida")
        data,ok = QInputDialog.getText(self,"Adicionar", "Digite o data da reserva no formato DD/MM/AAAA")
        horario,ok = QInputDialog.getText(self,"Adicionar", "Digite o horario da consulta no formato HH:MM")
        if(not(ok and data)):
            if(not(ok and horario)):
                return
        if(not(ok2 and sala)):
            return
        with patch('builtins', side_effect=[sala.lower()]):
            resultado = self.sistema.remover_reserva()
            QMessageBox.information(self, "Resultado", resultado)
    
    def consultar(self):
        resultado= self.sistema.consultar_disponibilidade()
        QMessageBox.information(self, " total reservado", resultado)
    



 
if __name__ == "__main__":
    app=QApplication(sys.argv)
    tela=TelaPrincipal()
    tela.show()
    sys.exit(app.exec_())


#def main ():
    #sistema = SistemaReservas()
   # while True:
       # print("Menu de Opções:")
       # print("1 - Adicionar reserva")
       # print("2 - Remover reserva")
       # print("3 - Consultar disponibilidade")
       # print("4 - Sair")

        #opcao = input("Escolha uma opção: ")
        
        #if opcao == "1":
        #    sala = input("Digite o nome da sala: ")
        #    data = input("Digite a data da reserva (formato DD/MM/AAAA): ")
        #    horario = input("Digite o horário da reserva (formato HH:MM): ")
        #    sistema.adicionar_reserva(sala, data, horario)

        #elif opcao == "2":
        #    sala = input("Digite o nome da sala: ")
        #    data = input("Digite a data da reserva (formato DD/MM/AAAA): ")
         #   horario = input("Digite o horário da reserva (formato HH:MM): ")
         #   sistema.remover_reserva(sala, data, horario)

        #elif opcao == "3":
        #    sala = input("Digite o nome da sala: ")
        #    data = input("Digite a data da reserva (formato DD/MM/AAAA): ")
         #   horario = input("Digite o horário da reserva (formato HH:MM): ")
        #    sistema.consultar_disponibilidade(sala, data, horario)

#elif opcao == "4":
    #print("*Encerrando o sistema de reservas. Obrigado por utilizar!*")
         #   break

#else:
          #  print("*Opção inválida. Por favor, escolha uma opção válida.*")
        

    #main()




        


        
