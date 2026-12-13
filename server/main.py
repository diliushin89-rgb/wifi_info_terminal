import socket
from network import get_network_info
from network import get_network_interface
from network import get_network_interfaces_status

# создание переменной для хранения название устройства,
# версию программы, состояние подключения и другие данные.

terminal_info = {
    "name": "Wi-Fi Info Terminal",
    "version": "0.1",
    "status": "OFFLINE",
    "wifi": "DISCONNECTED"
}

def show_terminal_info():
    print("\nИнформация о терминале:")

    print("Название:", terminal_info["name"])
    print("Версия:", terminal_info["version"])
    print("Статус:", terminal_info["status"])
    print("Wi-Fi:", terminal_info["wifi"])

def show_network_info():
    network_info = get_network_info()

    print("\nСетевая информация:")
    print("Имя компьютера:", network_info["hostname"])
    print("IP-адрес:", network_info["ip_address"])

    if network_info["internet"]:
        print("Интернет: доступен")
    else:
        print("Интернет: недоступен")

    interfaces = get_network_interface()

    print("\nИнформация об интерфейсах:")
    for interface_name, addresses in interfaces.items():
        for address in addresses:
            if address.family == socket.AF_INET:
                print(f"{interface_name}: {address.address}")

    interface_status = get_network_interfaces_status()

    print("\nСостояние интерфейсов:")
    for interface_name, stats in interface_status.items():
        if stats.isup:
            print(f"{interface_name}: Активен")
        else:
            print(f"{interface_name}: Не активен")

def main():
    show_terminal_info()
    show_network_info()

if __name__=="__main__":
    main()
