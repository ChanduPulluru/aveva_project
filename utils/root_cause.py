def energy_root_cause(data):

    reasons = []

    vibration = data.get("Vibration_mm_s", 0)
    motor_speed = data.get("Motor_Speed_RPM", 0)
    humidity = data.get("Humidity_Percent", 0)
    temperature = data.get("Temperature_C", 0)
    compression = data.get("Compression_Force_kN", 0)
    flow_rate = data.get("Flow_Rate_LPM", 0)

    # Equipment related issues
    if vibration > 5:
        reasons.append("High machine vibration → possible equipment wear or imbalance")

    if motor_speed > 1500:
        reasons.append("Motor running at high speed → motor overload and higher energy use")

    # Process issues
    if humidity > 70:
        reasons.append("High raw material moisture → longer drying time increases energy")

    if temperature > 100:
        reasons.append("High processing temperature → excessive heating energy")

    if compression > 25:
        reasons.append("High compression force → increased mechanical energy usage")

    if flow_rate > 20:
        reasons.append("High flow rate → increased pump energy consumption")

    # If nothing detected, still explain
    if len(reasons) == 0:
        reasons.append("Energy consumption above optimal level — possible combined process inefficiencies")

    return reasons