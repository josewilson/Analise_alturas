total_pessoas = 15
alturas = []
qtd_mulheres = 0
soma_altura_homens = 0
qtd_homens = 0

for i in range(1, total_pessoas + 1):
    print(f"\nPessoa {i}:")
    altura = float(input("Digite a altura (em metros): "))
    genero = input("Digite o gênero (M para Masculino / F para Feminino): ").strip().upper()

    alturas.append(altura)

    if genero == "M":
        soma_altura_homens += altura
        qtd_homens += 1
    elif genero == "F":
        qtd_mulheres += 1
    else:
        print("⚠️ Gênero inválido! Será desconsiderado.")

maior_altura = max(alturas)
menor_altura = min(alturas)

media_homens = soma_altura_homens / qtd_homens if qtd_homens > 0 else 0

print("\n===== RESULTADOS =====")
print(f"Maior altura do grupo: {maior_altura:.2f} m")
print(f"Menor altura do grupo: {menor_altura:.2f} m")

if qtd_homens > 0:
    print(f"Média de altura dos homens: {media_homens:.2f} m")
else:
    print("Não foram cadastrados homens, então não há média de altura masculina.")

print(f"Número de mulheres no grupo: {qtd_mulheres}")
