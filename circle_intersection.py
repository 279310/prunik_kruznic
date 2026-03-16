from circle_stats import has_intersection
from circles_intersection_draw import draw_data

circle1 = {"x": 0, "y": 0, "r": 2}
circle2 = {"x": 3, "y": 0, "r": 1}
x = has_intersection(circle1, circle2) #out: {'is_intersection': bool, 'intersection_count': num(0,1,2}

if x['is_intersection']
    print('Má průnik')
else:
    print('Nemá průnik')

print(f'počet průniků: {x['intersections_count']}')

draw_data(circle1, circle2)
