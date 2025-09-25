R = "\033[31m"
G = "\033[32m"
Y = "\033[43m"
reset = "\033[0m"
B = "\033[34m"
P = "\033[35m"
C = "\033[36m"
W = "\033[37m"
ital = "\033[3m"
neg = "\033[7m"
YL="\033[33m" 

print(f"Oi pode me chamar de {B}Din!{reset}")
print("Sou um assistente financeiro")
print(f"e eu vou te ajudar com as {B}contas{reset} e os {B}objetivos{reset}")
print("\n")
print("[DADOS PESSOAIS]")
print("\n")
print("Primeiro, preciso de algumas informações")
nome = input(f"Me diz teu {YL}nome{reset}: ") 
dia = input(f"O {YL}dia{reset} que tu nasceu: ")
mês = input(f"Agora o {YL}mês{reset}: ")
ano = input(f"E o {YL}ano{reset}: ")
print("\n")
print("---")
print("\n")

nascimento = f"{G}{dia}/{mês}/{ano}{reset}"

print("Muito bem, então conferindo seus dados, estou registrando aqui.")
print(f"{G}{nome}{reset}","nascimento em",nascimento)
print("\n")
print("[DADOS FINANCEIROS]")
print("\n")
print("Agora me informa por favor alguns dados financeiros")
dinheiro = float(input(f"Se você somar o dinheiro que tem guardado, me diz o total desse {YL}patrimônio{reset}: R$ "))
salário = float(input(f"me diz o teu {YL}salário{reset}: R$ "))
print("Sobre os seus gastos, me informa por partes por favor.")
aluguel = float(input(f"Quanto custa teu {YL}aluguel{reset}, (incluindo condomínio e outras taxas): R$ "))
gastos = float(input(f"Mais ou menos o quanto você gasta fazendo {YL}feira{reset} todo mês: R$ "))
comida = float(input(f"E com {YL} comida{reset} fora de casa, em média dá quanto: R$ "))
transporte = float(input(f"Na mobilidade, quanto que gasta com {YL}transporte{reset} (ônibus, uber, gasolina, etc): R$ "))
outros = float(input(f"Pra terminar, quanto você gasta com {YL}outros{reset} (lazer, roupas, etc): R$ "))
print()
print("---")
print()
print(f"Obrigado {G}{nome}{reset} resumindo as informações financeiras até agora.")
print("Os gastos discriminados são:")
print(f"{G}Aluguel{reset}: R$ ",aluguel,end=(""))
print("0")
print(f"{G}Feira{reset}: R$ ",gastos,end=(""))
print("0")
print(f"{G}Comida{reset}: R$ ",comida,end=(""))
print("0")
print(f"{G}Transporte{reset}: R$ ",transporte,end=(""))
print("0")
print(f"{G}Outros{reset}: R$ ",outros,end=(""))
print("0")
GASTOS_TOTAIS = aluguel+gastos+comida+transporte+outros
valor_resultante = salário - GASTOS_TOTAIS
print(f"{G}GASTOS TOTAIS{reset}: R$ ",GASTOS_TOTAIS,end=(""))
print("0")
print("\n")
print("---")
print("\n")
print("Pra terminar, calculando seu saldo mensal, com base em todos os gastos")
print(f"e no teu salário o valor resultante são de {G}R$ {valor_resultante}{reset}",end=(""))
print(f"{G}0{reset}")
print("Desse valor, considerando que qualquer investimento é válido,")
investir = float(input(f"o quanto você conseguiria {YL}investir{reset} todo mês: R$ "))
print(f"Ok, anotado, o valor do investimento mensal é {G}R$ {investir}{reset}",end=(""))
print(f"{G}0{reset}")
print("Acredito que coletei todas as informações necessárias")
print("Agora sim, vamos pensar no futuro! Você tem um proximo objetivo financeiro?")
print("Um desejo de adquirir ou realizar algo que você quer e que precisa de investimento?")
print("Exemplos de objetivos assim são:")
print("Comprar uma moto ou um carro, fazer uma viagem, comprar uma casa, fazer um curso, etc.")
objetivo = input(f"Qual seria esse seu próximo {YL}objetivo{reset} financeiro: ")
valor = float(input(f"Qual o valor do {YL}objetivo{reset} financeiro: R$ "))

print("Em uma conta simples que fiz aqui, sem considerar rendimentos ou inflação,")
print(f"com base na sua capacidade de investimento mensal de {G}R$ {investir}{reset}",end=(""))
print(f"{G}0{reset}")
print(f"e o seu patrimônio atual de {G}R$ {dinheiro}{reset}",end=(""))
print(f"{G}0{reset}")
print(f"Você conseguiria atingir esse valor de {G}R$ {valor}{reset}{G}0{reset} em:")
mês = (valor - dinheiro)//investir
final = end =("")
zero = "0"
print(f"{mês}{final}{zero} meses",)

anos = mês / 12
print(f"Ou {anos} anos")
print("Por hora, é isso que tenho para te ajudar")
print("Espero que tenha sido útil")
