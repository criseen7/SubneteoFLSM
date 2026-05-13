import ipaddress
import math

def calcular_flsm():
    print("--- Calculadora de Subneteo FLSM (Formato de Tabla) ---")
    
    try:
        # Entrada de datos
        ip_red_str = input("Ingresa la dirección IP de red (ej. 192.168.1.0): ")
        hosts_requeridos = int(input("Ingresa el número de hosts por LAN: "))
        
        

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    calcular_flsm()