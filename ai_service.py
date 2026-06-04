def analyze_sensor(sensor):

    temp = sensor["temperature"]

    if temp > 45:
        return "CRITICAL"

    elif temp > 35:
        return "WARNING"

    else:
        return "NORMAL"