import os
import time
os.system("cls")


arrayexame = []
arraypreco = []
preco_total = 0
desconto_convenio = 0
desconto_credito = 0
valor_a_pagar = 0
#Exame
while True:
    print("Exames: ")
    print("""
      =========== Exames ===========
      Código        Exame            Preço
      1        Hemograma Completo    R$20,00
      2        Raio-X                R$150,00
      3        Ultrassonografia      R$155,00
      4        Eletrocardiograma     R$40,00
      5        Tomografia            R%400,00
      6        Ressonância Magnética R$450,00
      7        Exame de Glicose      R$11,00
      """)
    
    
    codigo = str(input("Agende digitando o código do exame. (1-7): "))
    
    match codigo:
        case "1":
            preco_total += 20
            exame = "Código 1: Hemograma Completo"
            preco = "R$20,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "2":
            preco_total += 150
            exame = "Código 2: Raio-X"
            preco = "R$150,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "3":
            preco_total += 155
            exame = "Código 3: Ultrassonografia"
            preco = "R$155,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "4":
            preco_total += 40
            exame = "Código 4: Eletrocardiograma"
            preco = "R$40,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "5":
            preco_total += 400
            exame = "Código 5: Tomografia"
            preco = "R%400,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "6":
            preco_total += 450
            exame = "Código 6: Ressonância Magnética"
            preco = "R$450,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case "7":
            preco_total += 11
            exame = "Código 7: Exame de Glicose"
            preco = "R$11,00"
            arrayexame.append(exame)
            arraypreco.append(preco)
            print("(1) =  Sim | (0) = Não")
            escolha = str(input("Deseja agendar mais um exame? (1/0): "))
            if escolha != "1":
                break 
        case _:
            print("Código indisponivel! Tente novamente... \n")
            
    

while True:
    
    print("Formas de Pagamento")
    print("""
      =========== Pagamento ===========
      Código        Forma       Desconto
      1        Convênio            15% 
      2        Particular          0%
      3        Cartão De Crédito   8%
      """)
    
    print("Digite o código da forma de pagamento desejada. (1-3).")
    pagamento = int(input("Código: "))
    
    
    match pagamento:
        case 1:
            pag = "Convênio"
            valor_a_pagar = preco_total * 0.85
        case 2:
            pag = "Particular"
            valor_a_pagar = preco_total
        case 3:
            pag = "Cartão de Crédito"
            valor_a_pagar = preco_total * 0.92
        case _:
            print("Código indisponivel! Tente novamente... \n")

    print(f"Exame/s Agendado/s: {arrayexame}")
    print(f"Forma de Pagamento: {pag}")
    print(f"Preço/s: {arraypreco}")
    print(f"Preço Total (sem desconto): {preco_total}")
    print(f"Valor a Pagar: R${valor_a_pagar:.2f}")
    break
            