from network import get_network_info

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

def main():
    show_terminal_info()
    show_network_info()

if __name__=="__main__":
    main()
