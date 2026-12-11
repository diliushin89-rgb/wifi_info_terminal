import socket

def get_network_info():
    hostname = socket.gethostname() # возвращает имя текущего ПК
    ip_address = socket.gethostbyname(hostname) # получает IP-адрес по имени узла.

    # сохраняем результат в словарь.
    network_info = {
        "hostname": hostname,
        "ip_address": ip_address
    }

    return network_info