# CMAHG
#Ejercicio 13
# Calculo de salario con bono e impuesto
# constantes (por convencion, se escribe en mayúscula)
SALARIO_BASE = 3500.00           # Salario mensual en quetzales
BONO_PRODUCTIVIDAD = 500.00      # Bono mensual fijo
IMPUESTO = 0.12                  # 12%  de impuesto sobre el salario total

# Datos del empleado (variables)
nombre_empleado = "Lucia Gonzalez"
es_empleado_fijo = True

# Calculo del salario bruto (salario base + bono )
salario_bruto = SALARIO_BASE + BONO_PRODUCTIVIDAD

# Calculo del descuento por impuesto
descuento = salario_bruto * IMPUESTO

# Calculo del salario neto
salario_neto = salario_bruto - descuento

# Mostrar informacio
print("nombre del empleado:", nombre_empleado)
print("¿empleado fijo?:", es_empleado_fijo)
print("salario base:", SALARIO_BASE)
print("bono de productividado:", BONO_PRODUCTIVIDAD)
print("salario bruto:", salario_bruto)
print("descuento por impuesto:", descuento)
print("salario neto:", salario_neto)



