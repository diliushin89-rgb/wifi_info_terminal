import socket
import requests
import psutil

def get_local_ip(): # занимается получением локального IP.
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.connect(("192.0.2.1", 80)) # выбирает сетевой маршрут к указанному адресу.
        return sock.getsockname()[0] # возвращает локальный адрес сокета, берём первый элемент результата, то есть IP-адрес.

def check_internet(): # функция проверки интернета.
    try:
        response = requests.get("https://example.com", timeout=5)
        return response.status_code == 200
    except requests.RequestException:
        return False

def get_network_interface(): # основная сетевая информация.
    interfaces = psutil.net_if_addrs() # получение названия сетевых адаптеров и адреса.
    return interfaces

def get_network_interfaces_status(): # проверка состояния интерфейсов.
    interfaces_status = psutil.net_if_stats()
    return interfaces_status

def get_network_info():
    hostname = socket.gethostname() # возвращает имя текущего ПК
    ip_address = get_local_ip() # получает IP-адрес по имени узла.
    internet_available = check_internet()

    # сохраняем результат в словарь.
    network_info = {
        "hostname": hostname,
        "ip_address": ip_address,
        "internet": internet_available
    }

    return network_info
