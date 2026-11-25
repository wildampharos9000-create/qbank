# group 4: lost degree signs. Only the cards whose digits were really damaged get a block (3 of 18).
def q(i, *subs):
    t = CARDS[i]['q'].replace('\n', ' ')
    for a, b in subs:
        assert a in t, (i, a)
        t = t.replace(a, b)
    return t
P4 = 'PIPE|PIPE Problems 4|'
FIX = [
 dict(id=P4+'62', sets={'Q': q(P4+'62', ('250C', '25°C'), ('W/m2-oK', 'W/m2-K')), 'A': '998 W/m', 'B': '872 W/m', 'C': '762 W/m', 'D': '422 W/m'}, basis='q′ = πD[h(Ts − T∞) + εσ(Ts⁴ − Tsur⁴)] = 0.2199 × 4540 = 998 W/m (A). The stem printed "250C" for 25°C and "oK"; options said w/m2 but the answer is per metre of pipe: written W/m.'),
 dict(id='PIPE|ALCO Problem Sets|228', sets={'Q': q('PIPE|ALCO Problem Sets|228', ('1040C', '104°C'), ('9540C', '954°C'), ('3430C', '343°C'))}, basis='Q = 6(1.0045)(954 − 343) = 3682 kW; Δh = 2796 − 436 = 2360 kJ/kg; m = 1.56, so 1.55 kg/s (C). The stem printed 1040C, 9540C and 3430C (degree sign read as 0); written 104°C, 954°C, 343°C.'),
 dict(id=P4+'89', status='UNCHECKED', sets={'Q': q(P4+'89', ('23.880C', '23.88°C'), ('kg/see', 'kg/sec'), ('1600C', '160°C'), ('C02', 'CO2'), ('02', 'O2'))}, grade='reviewer answer; printed text corrected', basis='Stem repaired: 23.88°C, kg/sec, 160°C, CO2, O2. The 0.95 m answer needs a 40% velocity factor that the stem does not give, so it stays UNCHECKED.'),
]
