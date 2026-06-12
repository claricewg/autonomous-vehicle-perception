current_speed_mph = 60
obstacle_distance_ft = 100

while obstacle_distance_ft > 0:
    obstacle_distance_ft -= 15
    if obstacle_distance_ft > 50:
        print(f'path clear. cruising at 60 mph.')
    elif obstacle_distance_ft > 20:
        print(f'warning: obstacle detected. applying minor brakes')
        current_speed_mph -= 10
    else:
        print(f'EMERGENCY BRAKE TRIGGED')
        current_speed_mph = 0
    
    if current_speed_mph == 0:
        break

print('vehicle safely brought to a complete stop.')