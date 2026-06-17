from math import sqrt # Import bừa bãi gây ô nhiễm bộ nhớ

def calculate_distance(lat1, lon1, lat2, lon2):
    # Rõ ràng bị trùng lặp hoặc che mờ nếu có hàm trùng tên từ 'import *'
    x = lat2 - lat1
    y = lon2 - lon1
    d = sqrt(x**2 + y**2) * 111 # Quy đổi thô sơ ra km

    return d