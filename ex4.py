import math


# 1. Retângulo
print("\n[Retângulo]")
base_ret = float(input("Digite a base: "))
altura_ret = float(input("Digite a altura: "))
area_ret = base_ret * altura_ret
print(f"Área do Retângulo: {area_ret}")

# 2. Quadrado
print("\n[Quadrado]")
lado_quad = float(input("Digite o lado: "))
area_quad = lado_quad ** 2  # ** significa elevado ao quadrado
print(f"Área do Quadrado: {area_quad}")

# 3. Losango
print("\n[Losango]")
diag_maior = float(input("Digite a diagonal maior: "))
diag_menor = float(input("Digite a diagonal menor: "))
area_los = (diag_maior * diag_menor) / 2
print(f"Área do Losango: {area_los}")

# 4. Trapézio
print("\n[Trapézio]")
base_maior = float(input("Digite a base maior: "))
base_menor = float(input("Digite a base menor: "))
h_trap = float(input("Digite a altura (h): "))
area_trap = ((base_maior + base_menor) * h_trap) / 2
print(f"Área do Trapézio: {area_trap}")

# 5. Paralelograma
print("\n[Paralelograma]")
base_par = float(input("Digite a base: "))
altura_par = float(input("Digite a altura: "))
area_par = base_par * altura_par
print(f"Área do Paralelograma: {area_par}")

# 6. Triângulo
print("\n[Triângulo]")
base_tri = float(input("Digite a base: "))
altura_tri = float(input("Digite a altura: "))
area_tri = (base_tri * altura_tri) / 2
print(f"Área do Triângulo: {area_tri}")

# 7. Círculo
print("\n[Círculo]")
raio = float(input("Digite o raio (r): "))
area_circ = math.pi * (raio ** 2)
print(f"Área do Círculo: {area_circ:.2f}")  # O :.2f serve para mostrar só 2 casas decimais