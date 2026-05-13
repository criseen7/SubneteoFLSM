import ipaddress
import math

def calcular_flsm():
    print("--- Calculadora de Subneteo FLSM ---")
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
            
            # Cálculo de sobrantes (desde la IP después de la última PC hasta Broadcast - 1)
            sobrante_inicio = subred_addr + 5
            sobrante_fin = subred_addr + tamano_subred - 2
            print(f"Sobran: {sobrante_inicio} a {sobrante_fin}")
            # Mover a la siguiente subred
            ip_actual += tamano_subred
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    calcular_flsm()