time_string = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0
time_intervals = time_string.split(',')
for interval in time_intervals:
    interval = interval.replace(' ', '')
    minutes_in_interval = 0

    if 'h' in interval:
        h_index = interval.find('h')
        hours = int(interval[:h_index])
        minutes_in_interval += hours * 60
        interval = interval[h_index + 1:]

    if 'm' in interval:
       
        m_index = interval.find('m')
        minutes = int(interval[:m_index])
        minutes_in_interval += minutes
        interval = interval[m_index + 1:]

    if 's' in interval:
        
        seconds = int(interval[:-1])
        minutes_in_interval += seconds // 60 

    total_minutes += minutes_in_interval

print(total_minutes)