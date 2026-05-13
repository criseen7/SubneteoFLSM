import ipaddress
import math

def calcular_flsm():
    print("--- Calculadora de Subneteo FLSM (Formato de Tabla) ---")
    
    try:
        # Entrada de datos
        ip_red_str = input("Ingresa la dirección IP de red (ej. 192.168.1.0): ")
        hosts_requeridos = int(input("Ingresa el número de hosts por LAN: "))
        
        # 1. Calcular bits de host (n) -> 2^n - 2 >= hosts
        n = math.ceil(math.log2(hosts_requeridos + 2))
        prefijo = 32 - n
        tamano_subred = 2**n
        
        print(f"\n[INFO] Usando máscara / {prefijo} (Salto de red: {tamano_subred})")
        print("-" * 75)
        
        ip_actual = int(ipaddress.IPv4Address(ip_red_str))
        
        

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    calcular_flsm()