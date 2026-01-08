def hitung_rata_rata(data):
    return sum(data) / len(data)

def hitung_jumlah(data):
    return sum(data)

def parse_list(list_string):
    return list(map(int, list_string.split()))
