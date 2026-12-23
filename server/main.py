from network import get_network_info
from network import get_network_interfaces_info

# создание переменной для хранения название устройства,
# версию программы, состояние подключения и другие данные.

terminal_info = {
    "name": "Wi-Fi Info Terminal",
    "version": "0.1",
    "status": "OFFLINE",
    "wifi": "DISCONNECTED"
}

def show_terminal_info():  # Выводит основную информацию о терминале.

    print("\nИнформация о терминале:")

    print("Название:", terminal_info["name"])
    print("Версия:", terminal_info["version"])
    print("Статус:", terminal_info["status"])
    print("Wi-Fi:", terminal_info["wifi"])

def show_network_info(): # Получает и отображает сетевую информацию.
    network_info = get_network_info()
    interfaces_info = get_network_interfaces_info()
    print("\nСетевая информация:")
    print("Имя компьютера:", network_info["hostname"])
    print("IP-адрес:", network_info["ip_address"])

    if network_info["internet"]:
        print("Интернет: доступен")
    else:
        print("Интернет: недоступен")

    print("\nСостояние интерфейсов:")

    for interface in interfaces_info:
        interface_name = interface["name"]
        interface_address = interface["ipv4"]
        is_up = interface["is_up"]

        if is_up:
            status = "Активен"
        else:
            status = "Не активен"

        print(f"Name: {interface_name}\nIPv4: {interface_address}\nStatus: {status}\n")

def main():
    show_terminal_info()
    show_network_info()

if __name__=="__main__":
    main()
