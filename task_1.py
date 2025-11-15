input_string = '1h 45m,360s,25m,30m 120s,2h 60s'
input_list = input_string.replace(' ',',').split(',')
common_time = 0
for time in input_list:
    if 'h' in time:
        common_time += int(time.replace('h','')) * 60
    elif 'm' in time:
        common_time += int(time.replace('m',''))
    elif 's' in time:
        common_time += int(time.replace('s','')) // 60
print(common_time)