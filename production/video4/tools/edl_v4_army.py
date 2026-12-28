# Video 4: the beats shown with Army film of the same years, chosen by eye from the contact sheets.
# None of this film shows the Guard units named; every shot carries a label saying so.
P = '/home/user/Demo-Channel/production/video4/'
G = lambda n: P + 'graphics/' + n + '.png'
def F(film, t, at=False, ov=()): return ('film', film, t, at, tuple(G(o) for o in ov))
ARMY = {
    7: F('EAG', 274.5, ov=['V4_ov_8']),      # a company marching across an airfield
    56: F('ENG', 1536.0),                     # a truck convoy
    59: F('FOU', 1423.0),                     # an armoured carrier and trucks on a muddy road
    84: F('EAG', 1549.5),                     # paratroopers coming down
    86: F('EAG', 218.8, True),                # troops coming down a ship's gangway
    88: F('EAG', 373.0),                      # soldiers crouched in tall grass
    89: F('EAG', 515.0),                      # a patrol walking out of the brush
    100: F('ENG', 232.0),                     # a road through a valley, from the air
    102: F('ENG', 1473.0),                    # engineers building a log bunker
    103: F('FOU', 1562.0),                    # hills at the end of the day
    116: [P + 'graphics/V4_map_2.png', F('ENG', 861.6, True)],   # a howitzer battery firing
    118: F('EAG', 393.5),                     # soldiers watching through binoculars
    129: F('EAG', 1224.5),                    # the 101st Airborne Division's sign
    132: F('EAG', 583.0),                     # a howitzer firing, 101st Airborne
    148: F('FOU', 1700.0),                    # soldiers crossing a flooded field
    153: F('EAG', 663.9),                     # a soldier walking a trail
    154: F('EAG', 607.3),                     # a patrol through the grass
}
