def maior_numero(num1, num2, num3):
    numeros = [num1, num2, num3]
    maior = numeros[0]
    for numero in numeros[1:]:
        if numero > maior:
            maior = numero
    return maior


while True:
    try:
        num1 = float(input('Digite o primeiro número: '))
        num2 = float(input('Digite o segundo número: '))
        num3 = float(input('Digite o terceiro número: '))

        print(f'o maior número entre os três é: {maior_numero(num1, num2, num3)}')

        continuar = input('Deseja continuar? (s/n): ').lower()
        if continuar == 'n':
            print('Encerrando...')
            break
    
    except ValueError:
        print('entrada inválida. Digite apenas números.' )