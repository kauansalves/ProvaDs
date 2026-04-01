valor = int(input("Qual o valor do produto?"))
desc = float(input("Qual o percentual do desconto? (0.percentual)"))

valordesconto = valor * desc
valorfinal = valor - valordesconto

print(f"Valor final ={valorfinal}")