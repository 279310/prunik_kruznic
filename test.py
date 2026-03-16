from circle_stats import has_intersection, radius_sum

# --- TESTY PRO HAS_INTERSECTION ---

def test_has_intersection_two_points():
    # Běžný: Průnik ve dvou bodech (středy blízko sebe)
    result = has_intersection([0, 0, 5], [4, 0, 5])
    assert result == (True, 2)

def test_has_intersection_no_overlap():
    # Běžný: Bez průniku (kružnice jsou daleko od sebe)
    result = has_intersection([0, 0, 1], [10, 10, 1])
    assert result == (False, 0)

def test_has_intersection_touch():
    # Hraniční: Vnější dotyk v jednom bodě (vzdálenost 3 == součet r 2+1)
    result = has_intersection([0, 0, 2], [3, 0, 1])
    assert result == (True, 1)

def test_has_intersection_identical():
    # Hraniční: Identické kružnice (nekonečno průniků, značeno -1)
    result = has_intersection([2, 2, 4], [2, 2, 4])
    assert result == (True, -1)

def test_has_intersection_inside():
    # Negativní: Jedna kružnice uvnitř druhé, ale obvody se nedotýkají
    result = has_intersection([0, 0, 10], [1, 1, 2])
    assert result == (False, 0)

# --- TEST PRO RADIUS_SUM ---

def test_radius_sum_basic():
    # Samostatný test pro součet poloměrů (2.5 + 3.5 = 6.0)
    result = radius_sum([0, 0, 2.5], [0, 0, 3.5])
    assert result == 6.0