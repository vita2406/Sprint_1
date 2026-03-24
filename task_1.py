time_str = '1h 45m,360s,25m,30m 120s,2h 60s'
time_values = time_str.split(',')
total_minutes = 0
for value in time_values:
    value = value.strip()
    units = value.split()
    for unit in units:
        if 'h' in unit:
            hours = int(unit.replace('h', ''))
            total_minutes += hours * 60
        elif 'm' in unit:
            minutes = int(unit.replace('m', ''))
            total_minutes += minutes
        elif 's' in unit:
            seconds = int(unit.replace('s', ''))
            total_minutes += seconds // 60

print("Общее количество минут:", total_minutes)