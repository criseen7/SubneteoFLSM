# Calculadora de Subneteo FLSM

Calculadora de subneteo FLSM desarrollada en Python que permite generar automáticamente subredes, máscaras, rangos de hosts y gateways a partir de una dirección IP base y una cantidad de hosts requeridos.

---

# Descripción

Este programa automatiza el cálculo de subneteo utilizando la técnica **FLSM (Fixed Length Subnet Mask)**.

El usuario ingresa:

- Dirección IP de red
- Cantidad de hosts por LAN

Y el sistema calcula automáticamente:

- Bits necesarios para hosts
- Máscara de subred
- Prefijo CIDR
- Rangos de direcciones
- Gateway
- Direcciones IP para router, switch y PCs
- Hosts sobrantes

---

# Tecnologías utilizadas

- Python 3
- Librería `ipaddress`
- Librería `math`

---

# Fórmula utilizada

Para calcular los bits necesarios para hosts:

```python
2^n - 2 >= hosts
```

Donde:

- `n` = bits de host
- `hosts` = cantidad de hosts requeridos

El prefijo de red se obtiene mediante:

```python
prefijo = 32 - n
```

---

# Código del programa

```python
import ipaddress
import math

def calcular_flsm():
    print("--- Calculadora de Subneteo FLSM ---")
    try:
        ip_red_str = input("Ingresa la dirección IP de red (ej. 192.168.1.0): ")
        hosts_requeridos = int(input("Ingresa el número de hosts por LAN: "))

        # Calcular bits de host
        n = math.ceil(math.log2(hosts_requeridos + 2))
        prefijo = 32 - n
        tamano_subred = 2**n

        print(f"\n[INFO] Usando máscara /{prefijo} (Salto de red: {tamano_subred})")
        print("-" * 75)

        ip_actual = int(ipaddress.IPv4Address(ip_red_str))

        # Generar las primeras 4 subredes
        for i in range(1, 5):
            subred_addr = ipaddress.IPv4Address(ip_actual)

            print(f"\nLAN {i} | Rango: {subred_addr} hasta {subred_addr + tamano_subred - 1}")
            print(f"{'Dispositivo':<12} {'Interfaz':<10} {'Dirección IP':<15} {'Mask':<5} {'Gateway':<12}")
            print("-" * 75)

            print(f"{'R1':<12} {'fa0/' + str(i-1):<10} {str(subred_addr + 1):<15} {prefijo:<5} {'N/A':<12}")
            print(f"{'SW' + str(i):<12} {'VLAN 1':<10} {str(subred_addr + 2):<15} {prefijo:<5} {str(subred_addr + 1):<12}")
            print(f"{'PC' + str(2*i-1):<12} {'NIC':<10} {str(subred_addr + 3):<15} {prefijo:<5} {str(subred_addr + 1):<12}")
            print(f"{'PC' + str(2*i):<12} {'NIC':<10} {str(subred_addr + 4):<15} {prefijo:<5} {str(subred_addr + 1):<12}")

            sobrante_inicio = subred_addr + 5
            sobrante_fin = subred_addr + tamano_subred - 2

            print(f"Sobran: {sobrante_inicio} a {sobrante_fin}")

            ip_actual += tamano_subred

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    calcular_flsm()
```

---

# Ejemplo de ejecución

## Entrada

```text
Ingresa la dirección IP de red: 192.168.1.0
Ingresa el número de hosts por LAN: 30
```

## Salida

```text
[INFO] Usando máscara /27 (Salto de red: 32)

LAN 1 | Rango: 192.168.1.0 hasta 192.168.1.31

Dispositivo  Interfaz   Dirección IP   Mask  Gateway
---------------------------------------------------
R1           fa0/0      192.168.1.1    27    N/A
SW1          VLAN 1     192.168.1.2    27    192.168.1.1
PC1          NIC        192.168.1.3    27    192.168.1.1
PC2          NIC        192.168.1.4    27    192.168.1.1
```

---

# Estructura del proyecto

```text
Subneteo_FLSM/
│
├── Subneteo_FLSM.py
└── README.md
```

---

# Instalación y ejecución

## Clonar repositorio

```bash
git clone https://github.com/criseen7/SubneteoFLSM.git
```

## Entrar al proyecto

```bash
cd SubneteoFLSM
```

## Ejecutar programa

```bash
python Subneteo_FLSM.py
```

---

# Aplicaciones

Este proyecto puede utilizarse para:

- Prácticas de redes
- Simulación de subneteo
- Laboratorios de Cisco Packet Tracer
- Aprendizaje de direccionamiento IP
- Automatización de cálculos de red

---

# Conceptos implementados

- IPv4
- FLSM
- Máscaras de subred
- Gateway
- Hosts válidos
- Broadcast
- Saltos de red
- Automatización en Python

---

# Autor

Cristofer Raziel Hernández Bolaños

---

# Licencia

Proyecto de uso académico y educativo.
