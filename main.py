def op():
    opc=int(input("Digite a operação que deseja realizar (1-4): "))
    return opc

def som():
    print(f"{num_1} + {num_2} = {num_1+num_2}")

def sub():
    print(f"{num_1} - {num_2} = {num_1-num_2}")

def mult():
    print(f"{num_1} X {num_2} = {num_1*num_2}")

def div():
    print(f"{num_1} ÷ {num_2} = {num_1/num_2}")

while True:
    num_1=int(input("Digite o primeiro valor: "))
    num_2=int(input("Digite o segundo valor: "))
    op_selecionada=op()

    if op_selecionada==1:
        som()
    elif op_selecionada==2:
        sub()
    elif op_selecionada==3:
        mult()
    elif op_selecionada==4:
        if num_2==0:
            print("Valor inválido, insira um valor maior que zero.")
        else:
            div()
    else:
        print("Operação inválida.")