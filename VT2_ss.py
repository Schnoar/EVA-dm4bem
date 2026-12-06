## General imports ##
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import dm4bem

## Geometry ##
l_total = 14.0                                           #  Building length [m]
b_total = 8.0                                            #  Building width [m]
#h_total = 8.7                                           #  Building height [m]
Dicke_Wand_Beton_Aussen = 0.3                            #  Outer concrete wall thickness [m]
Dicke_Wand_Beton_Innen = 0.2                             #  Inner concrete wall thickness [m]
Dicke_Wand_Waermedaemmung = 0.1                          #  Thermal insulation thickness [m]
Dicke_Ziegel = 0.08                                      #  Brick thickness [m]
Dicke_Hinterlüftung = 0.05                               #  Ventilated cavity thickness [m]
Dicke_WD_Dach = 0.2                                      #  Thermal insulation thickness roof [m]
Dicke_Gipskarton = 0.03                                  #  Plasterboard thickness [m]
Dicke_Sparren = 0.1                                      #  Rafter thickness [m]

door = 0.9 * 2.1                                            #  Door [m²]

l_bad = 3.0                                              #  Bathroom length [m]
b_bad = 4.0                                              #  Bathroom width [m]
h_bad = 3.45                                             #  Mean height bathroom [m]
A_bad_Boden = l_bad * b_bad                              #  Area bathroom [m²]
V_bad = A_bad_Boden * h_bad                              #  Volume bathroom [m³]
S_bad_Fenster = 0.8 * 1.2                                #  Bathroom window area [m²]
S_bn = l_bad * h_bad - S_bad_Fenster                     #  Area exterior wall bathroom NORTH [m²]
S_bs = l_bad * h_bad - door                              #  Area interior wall bathroom SOUTH [m²]
S_be = b_bad * h_bad                                     #  Area interior wall bathroom EAST [m²]
S_bw = b_bad * h_bad                                     #  Area exterior wall bathroom WEST [m²]
S_bd = l_bad * (b_bad / np.cos(np.deg2rad(30)))          #  Roof area bathroom [m²]

l_zimmer_1 = 3.0                                         #  Length Room 1 [m]
b_zimmer_1 = 4.0                                         #  Width Room 1 [m]
h_zimmer_1 = 3.45                                         #  Mean height Room 1 [m]
A_zimmer_1_Boden = l_zimmer_1 * b_zimmer_1               #  Area Room 1 [m²]
V_zimmer_1 = A_zimmer_1_Boden * h_zimmer_1               #  Volume Room 1 [m³]
S_zimmer_1_Fenster = 1.2 * 1.5                           #  Area Room 1 window [m²]
S_z1n = l_zimmer_1 * h_zimmer_1 - S_zimmer_1_Fenster     #  Area exterior wall Room 1 NORTH [m²]
S_z1s = l_zimmer_1 * h_zimmer_1 - door                    #  Area interior wall Room 1 SOUTH [m²]
S_z1e = b_zimmer_1 * h_zimmer_1                          #  Area interior wall Room 1 EAST [m²]
S_z1w = b_zimmer_1 * h_zimmer_1                          #  Area interior wall Room 1 WEST [m²]
S_z1d = l_zimmer_1 * (b_zimmer_1 / np.cos(np.deg2rad(30)))  #  Roof area Room 1 [m²]

l_Eingang_Flur = 6.0                                     #  Length entrance hallway [m]
b_Eingang_Flur = 1.5                                     #  Width entrance hallway [m]
h_Eingang_Flur = 4.18                                     #  Mean height entrance hallway [m]
A_Eingang_Flur_Boden = l_Eingang_Flur * b_Eingang_Flur   #  Area entrance hallway [m²]
V_Eingang_Flur = A_Eingang_Flur_Boden * h_Eingang_Flur   #  Volume entrance hallway [m³]
S_fw = b_Eingang_Flur * h_Eingang_Flur                   #  Area exterior wall entrance hallway WEST [m²]
S_fe = b_Eingang_Flur * h_Eingang_Flur - door            #  Area interior wall entrance hallway EAST [m²]
S_fs = l_Eingang_Flur * h_Eingang_Flur - door            #  Area interior wall entrance hallway SOUTH [m²]
S_fn = l_Eingang_Flur * h_Eingang_Flur - 2*door          #  Area interior wall entrance hallway NORTH [m²]
S_fd = l_Eingang_Flur * (b_Eingang_Flur / np.cos(np.deg2rad(30)))  #  Roof area entrance hallway [m²]

l_zimmer_2 = 6.0                                         #  Length Room 2 [m]
b_zimmer_2 = 2.5                                         #  Width Room 2 [m]
h_zimmer_2 = 3.02                                        #  Mean height Room 2 [m]
A_zimmer_2_Boden = l_zimmer_2 * b_zimmer_2               #  Area Room 2 [m²]
V_zimmer_2 = A_zimmer_2_Boden * h_zimmer_2               #  Volume Room 2 [m³]
S_zimmer_2_Fenster = 1.2 * 1.5                           #  Area Room 2 window [m²]
S_z2w = b_zimmer_2 * h_zimmer_2                          #  Area exterior wall Room 2 WEST [m²]
S_z2e = b_zimmer_2 * h_zimmer_2                          #  Area interior wall Room 2 EAST [m²]
S_z2s = l_zimmer_2 * h_zimmer_2 - S_zimmer_2_Fenster     #  Area exterior wall Room 2 SOUTH [m²]
S_z2n = l_zimmer_2 * h_zimmer_2 - door                   #  Area interior wall Room 2 NORTH [m²]
S_z2d = l_zimmer_2 * (b_zimmer_2 / np.cos(np.deg2rad(30)))  #  Roof area Room 2 [m²]

l_wohnzimmer_kueche = 8.0                                                            #  Length living room/kitchen [m]
b_wohnzimmer_kueche = 9.0                                                            #  Width living room/kitchen [m]
h_wohnzimmer_kueche = 3.45                                                            #  Mean height living room/kitchen [m]
A_wohnzimmer_kueche_Boden = l_wohnzimmer_kueche * b_wohnzimmer_kueche                #  Area living room/kitchen [m²]
V_wohnzimmer_kueche = A_wohnzimmer_kueche_Boden * h_wohnzimmer_kueche                #  Volume living room/kitchen [m³]
S_w_k_Fenster_1 = 2.4 * 1.5                                            #  Area living room/kitchen window[m²]
S_w_k_Fenster_2 = 1.2 * 1.5                                            #  Area living room/kitchen window[m²]
S_w_k_Fenster_3 = 1.2 * 1.5                                            #  Area living room/kitchen window[m²]
S_w_k_Fenster_4 = 1.2 * 1.5                                            #  Area living room/kitchen window[m²]
S_w_k_Fenster_5 = 1.2 * 1.5                                            #  Area living room/kitchen window[m²]
S_w_k_d = l_wohnzimmer_kueche * (b_wohnzimmer_kueche / np.cos(np.deg2rad(30)))  #  Roof area living room/kitchen [m²]
S_w_k_d_n = l_wohnzimmer_kueche * (b_wohnzimmer_kueche / np.cos(np.deg2rad(30)))/2  #  Roof area living room/kitchen NORTH/SOUTH [m²]
S_w_k_d_s = l_wohnzimmer_kueche * (b_wohnzimmer_kueche / np.cos(np.deg2rad(30)))/2  #  Roof area living room/kitchen NORTH/SOUTH [m²]
S_wn = b_wohnzimmer_kueche * h_wohnzimmer_kueche - S_w_k_Fenster_1                                     #  Area exterior wall living room/kitchen NORTH [m²]
S_ws = b_wohnzimmer_kueche * h_wohnzimmer_kueche - S_w_k_Fenster_2 - S_w_k_Fenster_3                   #  Area exterior wall living room/kitchen SOUTH [m²]
S_we = l_wohnzimmer_kueche * h_wohnzimmer_kueche - S_w_k_Fenster_4 - S_w_k_Fenster_5                   #  Area exterior wall living room/kitchen EAST [m²]
S_ww = l_wohnzimmer_kueche * h_wohnzimmer_kueche - door                                                 #  Area exterior wall living room/kitchen WEST [m²]

## Materials and coefficients ##
Beton = dict(lambda_=1.7, rho=2300, c=880)                        #  concrete
Wärmedämmung = dict(lambda_=0.04, rho=30, c=1400)                 #  thermal insulation
Glas = dict(lambda_=1.0, rho=2500, c=750)                         #  glass
Luft = dict(lambda_=0.026, rho=1.2, c=1005)                       #  air
Ziegel = dict(lambda_=0.8, rho=1800, c=840)                       #  brick
Hinterlüftung = dict(lambda_=0.02, rho=1.2, c=1005)               #  ventilated cavity
WD_Dach = dict(lambda_=0.04, rho=30, c=1400)                      #  thermal insulation roof
Gipskarton = dict(lambda_=0.16, rho=800, c=1000)                  #  plasterboard
Sparren = dict(lambda_=0.13, rho=600, c=1600)                     #  rafters

U_W = 2.5                                                         #  thermal transmittance window [W/m²K] (im Kern)

## Radiation ##
sigma = 5.67e-8                                                   # Stefan-Boltzmann, W/(m2 K4)
Tm = 293.15                                                       # linearisation temperature, K
eps_wall, eps_glass = 0.85, 0.90                                  # emissivity of wall and glass
h_rad = 4 * sigma * Tm**3
F_window = {                                                      # shading factors
    "opposite_wall": 0.1296,
    "left_wall":     0.1953,
    "right_wall":    0.1953,
    "ceiling":       0.2683,
    "floor":         0.2116,
    "coplanar_wall": 0.0000
}
# Check the view-factor summation rule
assert abs(sum(F_window.values()) - 1.0) < 1e-3


h_conv = 7.7                                                      #  convection coefficient [W/m²K] according to dm4bem Vertical Indoor surface
h_out = 25.0                                                      #  outdoor convection coefficient conv+rad [W/m²K]
ACH_window = 0.5                                                  #  airwechselrate [1/h]
ACH_door = 0.5                                                    #  airwechselrate [1/h]
R_si = 0.13                                                       #  internal surface resistance [m²K/W]
R_se = 0.04                                                       #  external surface resistance [m²K/W]

sigma = 5.67e-8                                                   #  Stefan–Boltzmann constant [W/m²K⁴]
Tm = 273.15                                                       #  Umrechnung von °C in K


Kp = 0.1                                                         # heating [W/K]


## Formulas ##
G_conc = lambda h, S: h * S



## Parameters ##
T_out = 20               # Outdoor Temperature 
Tsp_Z2 = 18              # setpoint temperature Room 2
Tsp_WK_1 = 20            # setpoint temperature Living room 1
Tsp_WK_2 = 20            # setpoint temperature Living room 2
Tsp_WK_3 = 20            # setpoint temperature Living room 3
Tsp_Bad = 22             # setpoint temperature bathroom
Tsp_Z1 = 20              # setpoint temperature Room 1


## Thermal circuit ##
# nodes (139) branches (182)
A = np.zeros([182, 139])

A[0, 0] = 1                     # branch 1: -> theta_1
A[1, 0], A[1, 1] = -1, 1        # branch 2: theta_1 -> theta_2
A[2, 1], A[2, 2] = -1, 1        # branch 3: theta_2 -> theta_3
A[3, 2], A[3, 70] = -1, 1       # branch 4: theta_3 -> theta_71
A[107, 70], A[107, 3] = -1, 1   # branch 108: theta_71 -> theta_4
A[4, 3], A[4, 9] = -1, 1        # branch 5: theta_4 -> theta_10
A[5, 4]  =  1                   # branch 6: -> theta_5 
A[6, 4], A[6, 5] = -1, 1        # branch 7: theta_5 -> theta_6
A[7, 5], A[7, 6] = -1, 1        # branch 8: theta_6 -> theta_7
A[108, 6], A[108, 71] = -1, 1   # branch 9: theta_7 -> theta_72
A[8, 71], A[8, 7] = -1, 1       # branch 109: theta_72 -> theta_8
A[9, 7], A[9, 9] = -1, 1        # branch 10: theta_8 -> theta_10
A[10, 8] = 1                    # branch 11: -> theta_9
A[11, 8], A[11, 9] = -1, 1      # branch 12: theta_9 -> theta_10
A[12,9] = 1                     # branch 13: -> theta_10
A[13,9] = 1                     # branch 14: -> theta_10
A[14,9], A[14,10] = 1, -1       # branch 15: theta_11 -> theta_10
A[15,10],A[15,11] = 1, -1       # branch 16: theta_12 -> theta_11
A[16,11], A[16,12] = 1, -1      # branch 17: theta_13 -> theta_12
A[17,12], A[17,37] = 1, -1      # branch 18: theta_38 -> theta_13
A[18,9], A[18,37] = 1, -1       # branch 19: theta_38 -> theta_10
A[19,13], A[19,9] = -1, 1       # branch 20: theta_14 -> theta_10
A[20,14], A[20,13] = -1, 1      # branch 21: theta_15 -> theta_14
A[21,15], A[21,14] = -1, 1      # branch 22: theta_16 -> theta_15
A[22,33], A[22,15] = -1, 1      # branch 23: theta_34 -> theta_16
A[23,33] = 1                    # branch 24: -> theta_34
A[24,33] = 1                    # branch 25: -> theta_34
A[25,33] = 1                    # branch 26: -> theta_34
A[26,16] = 1                    # branch 27: -> theta_17
A[114, 16], A[114,77] = -1, 1   # branch 114: theta_17 -> theta_78
A[27,77], A[27,17] = -1, 1      # branch 28: theta_78 -> theta_18
A[28,17], A[28,18] = -1, 1      # branch 29: theta_18 -> theta_19
A[29,18], A[29,19] = -1, 1      # branch 30: theta_19 -> theta_20
A[30,19], A[30,33] = -1, 1      # branch 31: theta_20 -> theta_34
A[31,20] = 1                    # branch 32: -> theta_21
A[32,20], A[32,33] = -1, 1      # branch 33: theta_21 -> theta_34
A[33,33] = 1                    # branch 34: -> theta_34
A[34,21] = 1                    # branch 35: -> theta_22
A[115,21], A[115,78] = -1, 1    # branch 115: theta_22 -> theta_79
A[35,78], A[35,22] = -1, 1      # branch 36: theta_79 -> theta_23
A[36,22], A[36,23] = -1, 1      # branch 37: theta_23 -> theta_24
A[37,23], A[37,24] = -1, 1      # branch 38: theta_24 -> theta_25
A[38,24], A[38,33] = -1, 1      # branch 39: theta_25 -> theta_34
A[39,25] = 1                    # branch 40: -> theta_26
A[40,25], A[40,33] = -1, 1      # branch 41: theta_26 -> theta_34
A[41,33] = 1                    # branch 42: -> theta_34
A[42,33] = 1                    # branch 43: -> theta_34
A[43,26] = 1                    # branch 44: -> theta_27
A[44,26], A[44,33] = -1, 1      # branch 45: theta_27 -> theta_34
A[45,27] = 1                    # branch 46: -> theta_28
A[46,27], A[46,33] = -1, 1      # branch 47: theta_28 -> theta_34
A[47,33] = 1                    # branch 48: -> theta_34
A[48,28] = 1                    # branch 49: -> theta_29
A[49,28], A[49,33] = -1, 1      # branch 50: theta_29 -> theta_34
A[50,33] = 1                    # branch 51: -> theta_34
A[51,32] = 1                    # branch 52: -> theta_33
A[52,32], A[52,31] = -1, 1      # branch 53: theta_33 -> theta_32
A[53,31], A[53,76] = -1, 1      # branch 54: theta_32 -> theta_77
A[113, 76], A[113,30] = -1, 1   # branch 109: theta_77 -> theta_31
A[54,30], A[54,29] = -1, 1      # branch 55: theta_31 -> theta_30
A[55,29], A[55,33] = -1, 1      # branch 56: theta_30 -> theta_34
A[56,33], A[56,34] = -1, 1      # branch 57: theta_34 -> theta_35
A[57,34], A[57,35] = -1, 1      # branch 58: theta_35 -> theta_36
A[58,35], A[58,36] = -1, 1      # branch 59: theta_36 -> theta_37
A[59,36], A[59,37] = -1, 1      # branch 60: theta_37 -> theta_38
A[60,33], A[60,37] = -1, 1      # branch 61: theta_33 -> theta_38
A[61,38] = 1                    # branch 62: -> theta_39
A[62,38], A[62,39] = -1, 1      # branch 63: theta_39 -> theta_40
A[63,39], A[63,40] = -1, 1      # branch 64: theta_40 -> theta_41
A[64,40], A[64,72] = -1, 1      # branch 65: theta_41 -> theta_73
A[109, 72], A[109,41] = -1, 1   # branch 110: theta_73 -> theta_42
A[65,41], A[65,37] = -1, 1      # branch 66: theta_42 -> theta_38
A[66,42], A[66,37] = -1, 1      # branch 67: theta_43 -> theta_38
A[67,43], A[67,42] = -1, 1      # branch 68: theta_44 -> theta_43
A[68,44], A[68,43] = -1, 1      # branch 69: theta_45 -> theta_44
A[69,45], A[69,44] = -1, 1      # branch 70: theta_46 -> theta_45
A[70,45], A[70,37] = -1, 1      # branch 71: theta_46 -> theta_38
A[71,46] = 1                    # branch 72: -> theta_47
A[72,46], A[72,45] = -1, 1      # branch 73: theta_47 -> theta_46
A[73,45] = 1                    # branch 74: -> theta_46
A[74,50] = 1                    # branch 75: -> theta_51
A[75,50], A[75,49] = -1, 1      # branch 76: theta_51 -> theta_50
A[76,49], A[76,73] = -1, 1      # branch 77: theta_50 -> theta_74
A[110, 73], A[110,48] = -1, 1   # branch 111: theta_74 -> theta_49
A[77,48], A[77,47] = -1, 1      # branch 78: theta_49 -> theta_48
A[78,47], A[78,45] = -1, 1      # branch 79: theta_48 -> theta_46
A[79,54] = 1                    # branch 80: -> theta_55
A[80,54], A[80,53] = -1, 1      # branch 81: theta_55 -> theta_54
A[81,53], A[81,74] = -1, 1      # branch 82: theta_54 -> theta_75
A[111, 74], A[111,52] = -1, 1   # branch 112: theta_75 -> theta_53
A[82,52], A[82,51] = -1, 1      # branch 83: theta_53 -> theta_52
A[83,51], A[83,45] = -1, 1      # branch 84: theta_52 -> theta_46
A[84,45] = 1                    # branch 85: -> theta_46
A[85,55], A[85,45] = -1, 1      # branch 86: theta_56 -> theta_46
A[86,56], A[86,55] = -1, 1      # branch 87: theta_57 -> theta_56
A[87,57], A[87,56] = -1, 1      # branch 88: theta_58 -> theta_57
A[88,64], A[88,57] = -1, 1      # branch 89: theta_65 -> theta_58
A[89,64], A[89,37] = -1, 1      # branch 90: theta_65 -> theta_38
A[90,58], A[90,37] = -1, 1      # branch 91: theta_59 -> theta_38
A[91,59], A[91,58] = -1, 1      # branch 92: theta_60 -> theta_59
A[92,60], A[92,59] = -1, 1      # branch 93: theta_61 -> theta_60
A[93,64], A[93,60] = -1, 1      # branch 94: theta_65 -> theta_61
A[94,61], A[94,33] = -1, 1      # branch 95: theta_62 -> theta_34
A[95,62], A[95,61] = -1, 1      # branch 96: theta_63 -> theta_62
A[96,63], A[96,62] = -1, 1      # branch 97: theta_64 -> theta_63
A[97,64], A[97,63] = -1, 1      # branch 98: theta_65 -> theta_64
A[98,64] = 1                    # branch 99: -> theta_65
A[99,64] = 1                    # branch 100: -> theta_65
A[100,65], A[100,64] = -1, 1    # branch 101: theta_66 -> theta_65
A[101,65] = 1                   # branch 102: -> theta_66
A[102,66], A[102,64] = -1, 1    # branch 103: theta_67 -> theta_65
A[103,75], A[103,66] = -1, 1    # branch 104: theta_76 -> theta_67
A[112,67], A[112,75] = -1, 1    # branch 113: theta_68 -> theta_76
A[104,68], A[104,67] = -1, 1    # branch 105: theta_69 -> theta_68
A[105,69], A[105,68] = -1, 1    # branch 106: theta_70 -> theta_69
A[106,69] = 1                   # branch 107: -> theta_70
A[116,79] = 1                   # branch 117: -> theta_80
A[117,79], A[117,80] = -1, 1    # branch 118: theta_80 -> theta_81
A[118,80], A[118,81] = -1, 1    # branch 119: theta_81 -> theta_82
A[119,81], A[119,82] = -1, 1    # branch 120: theta_82 -> theta_83
A[120,82], A[120,83] = -1, 1    # branch 121: theta_83 -> theta_84
A[121,83], A[121,84] = -1, 1    # branch 122: theta_84 -> theta_85
A[122,84], A[122,85] = -1, 1    # branch 123: theta_85 -> theta_86
A[123,85], A[123,86] = -1, 1    # branch 124: theta_86 -> theta_87
A[124,86], A[124,87] = -1, 1    # branch 125: theta_87 -> theta_88
A[125,87], A[125,88] = -1, 1    # branch 126: theta_88 -> theta_89
A[126,88], A[126,9] = -1, 1     # branch 127: theta_89 -> theta_10
A[127,89] = 1                   # branch 128: -> theta_90
A[128,89], A[128,90] = -1, 1    # branch 129: theta_90 -> theta_91
A[129,90], A[129,91] = -1, 1    # branch 130: theta_91 -> theta_92
A[130,91], A[130,92] = -1, 1    # branch 131: theta_92 -> theta_93
A[131,92], A[131,93] = -1, 1    # branch 132: theta_93 -> theta_94
A[132,93], A[132,94] = -1, 1    # branch 133: theta_94 -> theta_95
A[133,94], A[133,95] = -1, 1    # branch 134: theta_95 -> theta_96
A[134,95], A[134,96] = -1, 1    # branch 135: theta_96 -> theta_97
A[135,96], A[135,97] = -1, 1    # branch 136: theta_97 -> theta_98
A[136,97], A[136,98] = -1, 1    # branch 137: theta_98 -> theta_99
A[137,98], A[137,37] = -1, 1    # branch 138: theta_99 -> theta_38
A[138,99] = 1                   # branch 139: -> theta_100
A[139,99], A[139,100] = -1, 1   # branch 140: theta_100 -> theta_101
A[140,100], A[140,101] = -1, 1  # branch 141: theta_101 -> theta_102
A[141,101], A[141,102] = -1, 1  # branch 142: theta_102 -> theta_103
A[142,102], A[142,103] = -1, 1  # branch 143: theta_103 -> theta_104
A[143,103], A[143,104] = -1, 1  # branch 144: theta_104 -> theta_105
A[144,104], A[144,105] = -1, 1  # branch 145: theta_105 -> theta_106
A[145,105], A[145,106] = -1, 1  # branch 146: theta_106 -> theta_107
A[146,106], A[146,107] = -1, 1  # branch 147: theta_107 -> theta_108
A[147,107], A[147,108] = -1, 1  # branch 148: theta_108 -> theta_109
A[148,108], A[148,45] = -1, 1   # branch 149: theta_109 -> theta_46
A[149,109] = 1                  # branch 150: -> theta_110
A[150,109], A[150,110] = -1, 1  # branch 151: theta_110 -> theta_111
A[151,110], A[151,111] = -1, 1  # branch 152: theta_111 -> theta_112
A[152,111], A[152,112] = -1, 1  # branch 153: theta_112 -> theta_113
A[153,112], A[153,113] = -1, 1  # branch 154: theta_113 -> theta_114
A[154,113], A[154,114] = -1, 1  # branch 155: theta_114 -> theta_115
A[155,114], A[155,115] = -1, 1  # branch 156: theta_115 -> theta_116
A[156,115], A[156,116] = -1, 1  # branch 157: theta_116 -> theta_117
A[157,116], A[157,117] = -1, 1  # branch 158: theta_117 -> theta_118
A[158,117], A[158,118] = -1, 1  # branch 159: theta_118 -> theta_119
A[159,118], A[159,33] = -1, 1   # branch 160: theta_119 -> theta_34
A[160,119] = 1                  # branch 161: -> theta_120
A[161,119], A[161,120] = -1, 1  # branch 162: theta_120 -> theta_121
A[162,120], A[162,121] = -1, 1  # branch 163: theta_121 -> theta_122
A[163,121], A[163,122] = -1, 1  # branch 164: theta_122 -> theta_123
A[164,122], A[164,123] = -1, 1  # branch 165: theta_123 -> theta_124
A[165,123], A[165,124] = -1, 1  # branch 166: theta_124 -> theta_125
A[166,124], A[166,125] = -1, 1  # branch 167: theta_125 -> theta_126
A[167,125], A[167,126] = -1, 1  # branch 168: theta_126 -> theta_127
A[168,126], A[168,127] = -1, 1  # branch 169: theta_127 -> theta_128
A[169,127], A[169,128] = -1, 1  # branch 170: theta_128 -> theta_129
A[170,128], A[170,33] = -1, 1   # branch 171: theta_129 -> theta_34
A[171,129] = 1                  # branch 172: -> theta_130
A[172,129], A[172,130] = -1, 1  # branch 173: theta_130 -> theta_131
A[173,130], A[173,131] = -1, 1  # branch 174: theta_131 -> theta_132
A[174,131], A[174,132] = -1, 1  # branch 175: theta_132 -> theta_133
A[175,132], A[175,133] = -1, 1  # branch 176: theta_133 -> theta_134
A[176,133], A[176,134] = -1, 1  # branch 177: theta_134 -> theta_135
A[177,134], A[177,135] = -1, 1  # branch 178: theta_135 -> theta_136
A[178,135], A[178,136] = -1, 1  # branch 179: theta_136 -> theta_137
A[179,136], A[179,137] = -1, 1  # branch 180: theta_137 -> theta_138
A[180,137], A[180,138] = -1, 1  # branch 181: theta_138 -> theta_139
A[181,138], A[181,64] = -1, 1   # branch 182: theta_139 -> theta_65






#A[107,8], A[107,10] = -1, 1     # branch 108: theta 9 - > theta 11
#A[108,8], A[108,13] = -1, 1     # branch 109: theta 9 -> theta 14
#A[109,8], A[109,7] = -1, 1      # branch 110; theta 9 -> theta 8
#A[110,8], A[110,3] = -1, 1      # branch 111: theta 9 -> theta 4
#A[111,46], A[111,51] = -1, 1    # branch 112: theta 47 -> theta 52
#A[112,46], A[112,47] = -1, 1    # branch 113: theta 47 -> theta 48
#A[113,46], A[113,55] = -1, 1    # branch 114: theta 47 -> theta 56
#A[114,46], A[114,44] = -1, 1    # branch 115: theta 47 -> theta 45
#A[115,65], A[115,57] = -1, 1    # branch 116: theta 66 -> theta 57
#A[116,65], A[116,60] = -1, 1    # branch 117: theta 66 -> theta 61
#A[117,65], A[117,66] = -1, 1    # branch 118: theta 66 -> theta 67
#A[118,65], A[118,63] = -1, 1    # branch 119: theta 66 -> theta 64


n_nodes = A.shape[1]            # number of thermal nodes




# Conductance matrix G

G = np.zeros([182])  # 182 branches
G[0] = h_out * S_z2w                                                                # Conductance 1; Convection Room 2 to outdoor air WEST
G[1] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_z2w                     # Conductance 2; Conduction Room 2 outer concrete wall WEST
G[2] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_z2w                     # Conductance 3; Conduction Room 2 outer concrete wall WEST
G[3] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z2w            # Conductance 4; Conduction Room 2 inner insulation WEST
G[107] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z2w          # Conductance 108; Conduction Room 2 inner insulation WEST
G[4] = h_conv * S_z2w                                                               # Conductance 5; Convection Room 2 to indoor air WEST
G[5] = h_out * S_z2s                                                                # Conductance 6; Convection Room 2 to outdoor air SOUTH
G[6] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_z2s                     # Conductance 7; Conduction Room 2 outer concrete wall SOUTH
G[7] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_z2s                     # Conductance 8; Conduction Room 2 inner concrete wall SOUTH
G[108] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z2s          # Conductance 109; Conduction Room 2 inner insulation SOUTH
G[8] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z2s            # Conductance 9; Conduction Room 2 outer insulation SOUTH
G[9] = h_conv *S_z2s                                                                # Conductance 10; Convection Room 2 to indoor air SOUTH
G[10] = 1 / (1 / (h_out * S_zimmer_2_Fenster) + 1 / (U_W * S_zimmer_2_Fenster))     # Conductance 11; Outdoor convection + glazing core in series Window Room 2 SOUTH
G[11] = h_conv * S_zimmer_2_Fenster                                                 # Conductance 12; Convection outdoor wall to indoor air (bathroom)
G[12] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_zimmer_2                     # Conductance 13; advection/infiltration Window Room 2 SOUTH
G[13] = Kp                                                                          # Conductance 14; HVAC Room 2
G[14] = h_conv * S_z2n                                                              # Conductance 15; Convection hallway to Room 2
G[15] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z2n                     # Conductance 16; Conduction hallway to Room 2
G[16] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z2n                     # Conductance 17; Room 2 to hallway
G[17] = h_conv * S_z2n                                                              # Conductance 18; Convection Room 2 to hallway
G[18] = Luft["rho"] * Luft["c"] * ACH_door/ 3600 * V_zimmer_2                       # Conductance 19; advection/infiltration Door Room 2 to hallway ##### Door Offen ####
G[19] = h_conv * S_z2e                                                              # Conductance 20; Convection Living room to Room 2
G[20] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z2e                     # Conductance 21; Conduction Living room to Room 2
G[21] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z2e                     # Conductance 22; Room 2 to Living room
G[22] = h_conv * S_z2e                                                              # Conductance 23; Convection Room 2 to Living room
G[23] = Kp                                                                          # Conductance 24; HVAC Living room 1
G[24] = Kp                                                                          # Conductance 25; HVAC Living room 2
G[25] = Kp                                                                          # Conductance 26; HVAC Living room 3
G[26] = h_out * S_wn                                                                # Conductance 27; Convection Living room to outdoor air NORTH
G[114] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_wn                    # Conductance 115; Conduction Living room outer concrete wall NORTH
G[27] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_wn                     # Conductance 29; Conduction Living room inner concrete wall NORTH
G[28] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_wn            # Conductance 30; Conduction Living room inner insulation NORTH
G[29] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_wn            # Conductance 31; Conduction Living room outer insulation NORTH
G[30] = h_conv * S_wn                                                               # Conductance 31; Convection Living room to indoor air NORTH
G[31] = 1 / (1 / (h_out * S_w_k_Fenster_1) + 1 / (U_W * S_w_k_Fenster_1))           # Conductance 32; Outdoor convection + glazing core in series Window living room/kitchen NORTH
G[32] = h_conv * S_w_k_Fenster_1                                                    # Conductance 33; Convection outdoor wall to indoor air (living room/kitchen) NORTH
G[33] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_wohnzimmer_kueche            # Conductance 34; advection/infiltration Window 1 living room/kitchen NORTH
G[34] = h_out * S_we                                                                # Conductance 35; Convection Living room to outdoor air EAST
G[115] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_we                     # Conductance 116; Conduction Living room outer concrete wall EAST
G[35] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_we                     # Conductance 36; Conduction Living room inner concrete wall EAST
G[36] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_we            # Conductance 37; Conduction Living room outer insulation EAST
G[37] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_we            # Conductance 38; Conduction Living room inner insulation EAST
G[38] = h_conv * S_we                                                               # Conductance 39; Convection Living room to indoor air EAST
G[39] = 1 / (1 / (h_out * S_w_k_Fenster_2) + 1 / (U_W * S_w_k_Fenster_2))           # Conductance 40; Outdoor convection + glazing core in series Window living room/kitchen EAST
G[40] = h_conv * S_w_k_Fenster_2                                                    # Conductance 41; Convection window 2 to indoor air (living room/kitchen) EAST
G[41] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_wohnzimmer_kueche            # Conductance 42; advection/infiltration Window 2 living room/kitchen EAST
G[42] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_wohnzimmer_kueche            # Conductance 43; advection/infiltration Window 3 living room/kitchen EAST
G[43] = 1 / (1 / (h_out * S_w_k_Fenster_3) + 1 / (U_W * S_w_k_Fenster_3))           # Conductance 44; Outdoor convection + glazing core in series Window 4 living room/kitchen EAST
G[44] = h_conv * S_w_k_Fenster_3                                                    # Conductance 45; Convection window 4 to indoor air (living room/kitchen) EAST
G[45] = 1 / (1 / (h_out * S_w_k_Fenster_4) + 1 / (U_W * S_w_k_Fenster_4))           # Conductance 46; Outdoor convection + glazing core in series Window 5 living room/kitchen SOUTH
G[46] = h_conv * S_w_k_Fenster_4                                                    # Conductance 47; Convection window 5 to indoor air (living room/kitchen) SOUTH
G[47] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_wohnzimmer_kueche            # Conductance 48; advection/infiltration Window 5 living room/kitchen SOUTH
G[48] = 1 / (1 / (h_out * S_w_k_Fenster_5) + 1 / (U_W * S_w_k_Fenster_5))           # Conductance 49; Outdoor convection + glazing core in series Window 6 living room/kitchen SOUTH
G[49] = h_conv * S_w_k_Fenster_5                                                    # Conductance 50; Convection Window 6 to indoor air (living room/kitchen) SOUTH
G[50] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_wohnzimmer_kueche            # Conductance 51; advection/infiltration Window 6 living room/kitchen SOUTH
G[51] = h_out * S_ws                                                                # Conductance 52; Convection Living room to outdoor air SOUTH
G[52] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_ws                     # Conductance 53; Conduction Living room outer concrete wall SOUTH
G[53] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_ws                     # Conductance 54; Conduction Living room inner concrete wall SOUTH
G[113] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_ws           # Conductance 114; Conduction Living room outer insulation SOUTH
G[54] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_ws            # Conductance 55; Conduction Living room  inner insulation SOUTH
G[55] = h_conv * S_ws                                                               # Conductance 56; Convection Living room to indoor air SOUTH
G[56] = h_conv * S_fe                                                               # Conductance 57; Convection hallway to living room/kitchen
G[57] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_fe                      # Conductance 58; Conduction hallway to living room/kitchen
G[58] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_fe                      # Conductance 59; Conduction living room/kitchen to hallway
G[59] = h_conv * S_fe                                                               # Conductance 60; Convection living room/kitchen to hallway
G[60] = Luft["rho"] * Luft["c"] * ACH_door/ 3600 * V_wohnzimmer_kueche              # Conductance 61; advection/infiltration Door living room/kitchen to hallway ##### Door Offen ####
G[61] = h_out * S_fw                                                                # Conductance 62; Convection hallway to outdoor air WEST
G[62] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_fw                     # Conductance 63; Conduction hallway outer concrete wall WEST
G[63] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_fw                     # Conductance 64; Conduction hallway inner concrete wall WEST
G[64] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_fw            # Conductance 65; Conduction hallway outer insulation WEST
G[109] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_fw           # Conductance 110; Conduction hallway inner insulation WEST
G[65] = h_conv * S_fw                                                               # Conductance 66; Convection hallway to indoor air WEST
G[66] = h_conv * S_bn                                                               # Conductance 67; Convection hallway to bathroomezimmer
G[67] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_bn                      # Conductance 68; Conduction hallway to bathroomezimmer
G[68] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_bn                      # Conductance 69; Conduction bathroomezimmer to hallway
G[69] = h_conv * S_bn                                                               # Conductance 70; Convection bathroomezimmer to hallway
G[70] = Luft["rho"] * Luft["c"] * ACH_door/ 3600 * V_bad                            # Conductance 71; advection/infiltration Door hallway to bathroomezimmer ##### Door Offen ####
G[71] = 1 / (1 / (h_out * S_bad_Fenster) + 1 / (U_W * S_bad_Fenster))               # Conductance 72; Outdoor convection + glazing core in series Window bathroomezimmer NORTH
G[72] = h_conv * S_bad_Fenster                                                      # Conductance 73; Convection window bathroomezimmer to indoor air (bathroomezimmer) NORTH
G[73] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_Eingang_Flur                 # Conductance 74; advection/infiltration Window bathroomezimmer NORTH    
G[74] = h_out * S_bn                                                                # Conductance 75; Convection Wall bathroomezimmer to outdoor air NORTH
G[75] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_bn                     # Conductance 76; Conduction bathroomezimmer outer concrete wall NORTH
G[76] = Beton["lambda_" ] / (Dicke_Wand_Beton_Aussen / 2) * S_bn                    # Conductance 77; Conduction bathroomezimmer inner concrete wall NORTH
G[110] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_bn           # Conductance 111; Conduction bathroomezimmer outer insulation NORTH
G[77] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_bn            # Conductance 78; Conduction bathroomezimmer inner insulation NORTH
G[78] = h_conv * S_bn                                                               # Conductance 79; Convection bathroomezimmer to indoor air NORTH
G[79] = h_out * S_bw                                                                # Conductance 80; Convection Wall bathroomezimmer to outdoor air WEST
G[80] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_bw                     # Conductance 81; Conduction bathroomezimmer outer concrete wall WEST
G[81] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2) * S_bw                     # Conductance 82; Conduction bathroomezimmer inner concrete wall WEST
G[111] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_bw           # Conductance 112; Conduction bathroomezimmer outer insulation WEST
G[82] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_bw            # Conductance 83; Conduction bathroomezimmer inner insulation WEST
G[83] = h_conv * S_bw                                                               # Conductance 84; Convection BAdezimmer to indoor air WEST
G[84] = Kp                                                                          # Conductance 85; HVAC bathroom
G[85] = h_conv * S_be                                                               # Conductance 86; Convection from Room 1 to bathroomezimmer
G[86] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_be                      # Conductance 87; Conduction from Room 1 to bathroomezimmer
G[87] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z1w                     # Conductance 88; Conduction from bathroomezimmer to Room 1
G[88] = h_conv * S_z1w                                                              # Conductance 89; Convection from bathroomezimmer to Room 1
G[89] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_Eingang_Flur                 # Conductance 90; advection/infiltration Door Room 1 -hallway ### Door offen ### 
G[90] = h_conv * S_z1s                                                              # Conductance 91; Convection Room 1 to hallway
G[91] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2 ) * S_z1s                    # Conductance 92; Conduction Room 1 to hallway
G[92] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2) * S_z1s                     # Conductance 93; Conduction hallway to Room 1
G[93] = h_conv * S_z1s                                                              # Conductance 94; Convection hallway to Room 1
G[94] = h_conv * S_z1e                                                              # Conductance 95; Convection Room 1 to Living room
G[95] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2 ) * S_z1e                    # Conductance 96; Conduction Room 1 to Living room
G[96] = Beton["lambda_"] / (Dicke_Wand_Beton_Innen / 2 ) * S_z1e                    # Conductance 97; Conduction Living room to Room 1
G[97] = h_conv * S_z1e                                                              # Conductance 98; Convection Living room to Room 1
G[98] = Kp                                                                          # Conductance 99; HVAC Room 1
G[99] = Luft["rho"] * Luft["c"] * ACH_window/ 3600 * V_zimmer_1                     # Conductance 100; advection/infiltration Window Room 1
G[101] = 1 / (1 / (h_out * S_zimmer_1_Fenster) + 1 / (U_W * S_zimmer_1_Fenster))    # Conductance 101; Outdoor convection + glazing core in series Window Room 1 NORTH 
G[100] = h_conv * S_zimmer_1_Fenster                                                # Conductance 102; Convection window Room 1 to indoor air (Room 1) NORTH
G[102] = h_conv * S_z1n                                                             # Conductance 103; Convection Room 1 to indoor Air NORTH
G[105] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2 ) * S_z1n                  # Conductance 105; Conduction Room 1 outer concrete wall NORTH
G[104] = Beton["lambda_"] / (Dicke_Wand_Beton_Aussen / 2 ) * S_z1n                  # Conductance 106; Conduction Room 1 inner concrete wall NORTH
G[112] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z1n          # Conductance 113; Conduction Room 1 outer insulation NORTH
G[103] = Wärmedämmung["lambda_"] / (Dicke_Wand_Waermedaemmung / 2) * S_z1n          # Conductance 104; Conduction Room 1 innerinsulation NORTH
G[106] = h_out * S_z1n                                                              # Conductance 107; Convection Room 1 Wall to outdoor air
G[116] = h_out * S_z2d                                                              # Conductance 117; Convection Roof outside Room 2                                                           # Conductance 116; Convection Room 2 Wall to outdoor air
G[117] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_z2d                                 # Conductance 118; Conduction Roof outside Room 2 brick
G[118] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_z2d               # Conductance 119; Conduction Roof outside Room 2 ventilated cavity
G[119] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_z2d               # Conductance 120; Conduction Roof inside Room 2 ventilated cavity
G[120] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_z2d                           # Conductance 121; Conduction Roof outside Room 2 WD roof
G[121] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_z2d                           # Conductance 122; Conduction Roof inside Room 2 WD roof
G[122] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_z2d                           # Conductance 123; Conduction Roof outside Room 2 rafters
G[123] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_z2d                           # Conductance 124; Conduction Roof inside Room 2 rafters
G[124] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_z2d                     # Conductance 125; Conduction Roof outside Room 2 plasterboard
G[125] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_z2d                     # Conductance 126; Conduction Roof inside Room 2 plasterboard
G[126] = h_conv * S_z2d                                                             # Conductance 127; Convection Roof inside Room 2 to indoor air
G[127] = h_out * S_fd                                                               # Conductance 128; Convection Roof outside hallway
G[128] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_fd                                  # Conductance 129; Conduction Roof outside hallway brick
G[129] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_fd                # Conductance 130; Conduction Roof outside hallway ventilated cavity
G[130] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_fd                # Conductance 131; Conduction Roof inside hallway ventilated cavity
G[131] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_fd                            # Conductance 132; Conduction Roof outside hallway WD roof
G[132] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_fd                            # Conductance 133; Conduction Roof inside hallway WD roof
G[133] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_fd                            # Conductance 134; Conduction Roof outside hallway rafters
G[134] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_fd                            # Conductance 135; Conduction Roof inside hallway rafters
G[135] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_fd                      # Conductance 136; Conduction Roof outside hallway plasterboard
G[136] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_fd                      # Conductance 137; Conduction Roof inside hallway plasterboard
G[137] = h_conv * S_fd                                                              # Conductance 138; Convection Roof inside hallway to indoor air
G[138] = h_out * S_bd                                                               # Conductance 139; Convection Roof outside bathroomezimmer
G[139] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_bd                                  # Conductance 140; Conduction Roof outside bathroomezimmer brick
G[140] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_bd                # Conductance 141; Conduction Roof outside bathroomezimmer ventilated cavity
G[141] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_bd                # Conductance 142; Conduction Roof inside bathroomezimmer ventilated cavity
G[142] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_bd                            # Conductance 143; Conduction Roof outside bathroomezimmer WD roof
G[143] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_bd                            # Conductance 144; Conduction Roof inside bathroomezimmer WD roof
G[144] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_bd                            # Conductance 145; Conduction Roof outside bathroomezimmer rafters
G[145] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_bd                            # Conductance 146; Conduction Roof inside bathroomezimmer rafters
G[146] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_bd                      # Conductance 147; Conduction Roof outside bathroomezimmer plasterboard
G[147] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_bd                      # Conductance 148; Conduction Roof inside bathroomezimmer plasterboard
G[148] = h_conv * S_bd                                                              # Conductance 149; Convection Roof inside bathroomezimmer to indoor air
G[149] = h_out * S_w_k_d_s                                                          # Conductance 150; Convection Roof outside living room/kitchen SOUTH
G[150] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_w_k_d_s                             # Conductance 151; Conduction Roof outside living room/kitchen SOUTH brick
G[151] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_w_k_d_s           # Conductance 152; Conduction Roof outside living room/kitchen SOUTH ventilated cavity
G[152] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_w_k_d_s           # Conductance 153; Conduction Roof inside living room/kitchen SOUTH ventilated cavity
G[153] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_w_k_d_s                       # Conductance 154; Conduction Roof outside living room/kitchen SOUTH WD roof
G[154] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_w_k_d_s                       # Conductance 155; Conduction Roof inside living room/kitchen SOUTH WD roof
G[155] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_w_k_d_s                       # Conductance 156; Conduction Roof outside living room/kitchen SOUTH rafters
G[156] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_w_k_d_s                       # Conductance 157; Conduction Roof inside living room/kitchen SOUTH rafters
G[157] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_w_k_d_s                 # Conductance 158; Conduction Roof outside living room/kitchen SOUTH plasterboard
G[158] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_w_k_d_s                 # Conductance 159; Conduction Roof inside living room/kitchen SOUTH plasterboard
G[159] = h_conv * S_w_k_d_s                                                         # Conductance 160; Convection Roof inside living room/kitchen SOUTH to indoor air
G[160] = h_out * S_w_k_d_n                                                          # Conductance 161; Convection Roof outside living room/kitchen NORTH
G[161] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_w_k_d_n                             # Conductance 162; Conduction Roof outside living room/kitchen NORTH brick
G[162] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_w_k_d_n           # Conductance 163; Conduction Roof outside living room/kitchen NORTH ventilated cavity
G[163] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_w_k_d_n           # Conductance 164; Conduction Roof inside living room/kitchen NORTH ventilated cavity
G[164] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_w_k_d_n                       # Conductance 165; Conduction Roof outside living room/kitchen NORTH WD roof
G[165] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_w_k_d_n                       # Conductance 166; Conduction Roof inside living room/kitchen NORTH WD roof
G[166] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_w_k_d_n                       # Conductance 167; Conduction Roof outside living room/kitchen NORTH rafters
G[167] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_w_k_d_n                       # Conductance 168; Conduction Roof inside living room/kitchen NORTH rafters
G[168] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_w_k_d_n                 # Conductance 169; Conduction Roof inside living room/kitchen NORTH plasterboard
G[169] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_w_k_d_n                 # Conductance 170; Convection Roof inside living room/kitchen NORTH to indoor air
G[170] = h_conv * S_z1d                                                             # Conductance 171; Convection Roof inside living room/kitchen NORTH to indoor air
G[171] = h_out * S_z1d                                                              # Conductance 172; Convection Roof outside Room 1 NORTH
G[172] = Ziegel["lambda_"] / (Dicke_Ziegel) * S_z1d                                 # Conductance 173; Conduction Roof outside Room 1 NORTH brick
G[173] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_z1d               # Conductance 174; Conduction Roof outside Room 1 NORTH ventilated cavity
G[174] = Hinterlüftung["lambda_"] / (Dicke_Hinterlüftung / 2) * S_z1d               # Conductance 175; Conduction Roof inside Room 1 NORTH ventilated cavity
G[175] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_z1d                           # Conductance 176; Conduction Roof outside Room 1 NORTH WD roof
G[176] = WD_Dach["lambda_"] / (Dicke_WD_Dach / 2) * S_z1d                           # Conductance 177; Conduction Roof inside Room 1 NORTH WD roof
G[177] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_z1d                           # Conductance 178; Conduction Roof outside Room 1 NORTH rafters
G[178] = Sparren["lambda_"] / (Dicke_Sparren / 2) * S_z1d                           # Conductance 179; Conduction Roof inside Room 1 NORTH rafters
G[179] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_z1d                     # Conductance 180; Conduction Roof inside Room 1 NORTH plasterboard
G[180] = Gipskarton["lambda_"] / (Dicke_Gipskarton / 2) * S_z1d                     # Conductance 181; Convection Roof inside Room 1 NORTH to indoor air
G[181] = h_conv * S_z1d                                                             # Conductance 182; Convection Roof inside Room 1 NORTH to indoor air





#G[107] = h_rad * S_zimmer_2_window * F_window["opposite_wall"]                     # Conductance 108; long-wave radiation Window Room 2 to Wall hallway
#G[108] = h_rad * S_zimmer_2_window * F_window["right_wall"]                        # Conductance 109; long-wave radiation Window Room 2 to Wall Living room
#G[109] = h_rad * S_zimmer_2_window * F_window["coplanar_wall"]                     # Conductance 110; Long-Wave Radiation Window Room 2 to Outdoor Wall SOUTH
#G[110] = h_rad * S_zimmer_2_window * F_window["left_wall"]                         # Conductance 111; long-wave radiation Window Room 2 to Outdoor Wall WEST
#G[111] = h_rad * S_bad_window * F_window["left_wall"]                              # Conductance 112; long-wave radiation Window bathroom to Outdoor Wall WEST
#G[112] = h_rad * S_bad_window * F_window["coplanar_wall"]                          # Conductance 113; long-wave radiation Window bathroom to Outdoor Wall NORTH
#G[114] = h_rad * S_bad_window * F_window["right_wall"]                             # Conductance 114; long-wave radiation Window bathroom to Indoor Wall EAST
#G[115] = h_rad * S_bad_window * F_window["opposite_wall"]                          # Conductance 115; Long-Wave Radiation Window bathroom to Indoor Walll SOUTH
#G[116] = h_rad * S_zimmer_1_window * F_window["left_wall"]                         # Conductance 116; Long-Wave Radiation Window Room 1 to Indoor Wall WEST
#G[117] = h_rad * S_zimmer_1_window * F_window["opposite_wall"]                     # Conductance 117; Long-Wave Radiation Window Room 1 to Indoor Wall SOUTH
#G[118] = h_rad * S_zimmer_1_window * F_window["coplanar_wall"]                     # Conductance 118; Long-Wave Radiation Window Room 1 to Outddor Wall NORTH
#G[119] = h_rad * S_zimmer_1_window * F_window["right_wall"]                        # Conducatnce 119; Long-Wave Radiation Window Room 1 to Indoor Wall EAST 

G_matrix = np.diag(G)


# Capacity Matrix C
C = np.zeros(139)

C[1] = Beton["rho"] * Beton["c"] * S_z2w * Dicke_Wand_Beton_Aussen                      # Node 2 Capacity Outdoor Wall Room 2 Concrete WEST
C[5] = Beton["rho"] * Beton["c"] * S_z2s * Dicke_Wand_Beton_Aussen                      # Node 6 Capacity Outdoor Wall Room 2 Concrete SOUTH
C[9] = Luft["rho"] * Luft["c"] * V_zimmer_2                                             # Node 10 Capacity Air Room 2
C[11] = Beton["rho"] * Beton["c"] * S_z1n * Dicke_Wand_Beton_Innen                      # Node 12 Capacity Indoor Wall Room 2 North
C[15] = Beton["rho"] * Beton["c"] * S_z2e * Dicke_Wand_Beton_Innen                      # Node 16 Capacity Indoor Wall hallway Concrete Room 2 EAST
C[18] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_wn * Dicke_Wand_Waermedaemmung      # Node 19 Capacity Outdoor Wall Living room Insulation NORTH
C[24] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_we * Dicke_Wand_Waermedaemmung      # Node 25 Capacity Outdoor Wall Living room Insulation EAST
C[30] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_ws * Dicke_Wand_Waermedaemmung      # Node 31 Capacity Outdoor Wall Living room Insulation SOUTH
C[31] = Beton["rho"] * Beton["c"] * S_ws * Dicke_Wand_Beton_Aussen                      # Node 32 Capacity Outdoor Wall Living room Concrete SOUTH
C[33] = Luft["rho"] * Luft["c"] * V_wohnzimmer_kueche                                   # Node 34 Capacity Air living room/kitchen
C[35] = Beton["rho"] * Beton["c"] * S_fe * Dicke_Wand_Beton_Innen                       # Node 36 Capacity Indoor Wall hallway Concrete EAST
C[37] = Luft["rho"] * Luft["c"] * V_Eingang_Flur                                        # Node 38 Capacity Air hallway
C[39] = Beton["rho"] * Beton["c"] * S_fw * Dicke_Wand_Beton_Innen                       # Node 40 Capacity Outdoor Wall hallway Concrete EAST
C[43] = Beton["rho"] * Beton["c"] * S_bs * Dicke_Wand_Beton_Innen                       # Node 44 Capacity Indoor Wall bathroomezimmer Concrete South
C[45] = Luft["rho"] * Luft["c"] * V_bad                                                 # Node 46 Capacity Air bathroomezimmer
C[48] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_bn * Dicke_Wand_Waermedaemmung      # Node 49 Capacity Outdoor Wall bathroomezimmer Insulation NORTH
C[49] = Beton["rho"] * Beton["c"] * S_bn * Dicke_Wand_Beton_Aussen                      # Node 50 Capacity Outdoor Wall bathroomezimmer Concrete NORTH
C[52] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_bw * Dicke_Wand_Waermedaemmung      # Node 53 Capacity Outdoor Wall bathroomezimmer Insulation WEST
C[53] = Beton["rho"] * Beton["c"] * S_bw * Dicke_Wand_Beton_Aussen                      # Node 54 Capacity Outdoor Wall bathroomezimmer Concrete WEST
C[57] = Beton["rho"] * Beton["c"] * S_z1e * Dicke_Wand_Beton_Innen                      # Node 58 Capacity Indoor Wall Room 1 Concrete EAST
C[59] = Beton["rho"] * Beton["c"] * S_z1s * Dicke_Wand_Beton_Innen                      # Node 60 Capacity Indoor Wall Room 1 Concrete SOUTH
C[62] = Beton["rho"] * Beton["c"] * S_z1w * Dicke_Wand_Beton_Innen                      # Node 63 Capacity Indoor Wall Room 1 Concrete WEST
C[64] = Luft["rho"] * Luft["c"] * V_zimmer_1                                            # Node 65 Capacity Air Room 1
C[68] = Beton["rho"] * Beton["c"] * S_z1n * Dicke_Wand_Beton_Aussen                     # Node 69 Capacity Outdoor Wall Room 1 Concrete NORTH
C[70] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_z2w * Dicke_Wand_Waermedaemmung     # Node 71 Capacity Outdoor Wall Room 2 WEST
C[71] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_z2s * Dicke_Wand_Waermedaemmung     # Node 72 Capacity Outdoor Wall Room 2 Insulation SOUTH
C[72] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_fw * Dicke_Wand_Waermedaemmung      # Node 73 Capacity Outdoor Wall hallway Insulation EAST
C[75] = Wärmedämmung["rho"] * Wärmedämmung["c"] * S_z1n * Dicke_Wand_Waermedaemmung     # Node 76 Capacity Outdoor Wall Room 1 Insulation NORTH
C[77] = Beton["rho"] * Beton["c"] * S_wn * Dicke_Wand_Beton_Innen                       # Node 78 Capacity Outdoor Wall Living room Concrete NORTH
C[78] = Beton["rho"] * Beton["c"] * S_we * Dicke_Wand_Beton_Innen                       # Node 79 Capacity Outdoor Wall Living room Concrete EAST
C[81] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_z2d * Dicke_Hinterlüftung         # Node 82 Capacity ventilated cavity roof Room 2
C[83] = WD_Dach["rho"] * WD_Dach["c"] * S_z2d * Dicke_WD_Dach                           # Node 84 Capacity thermal insulation roof Room 2
C[85] = Sparren["rho"] * Sparren["c"] * S_z2d * Dicke_Sparren                           # Node 86 Capacity rafters roof Room 2
C[87] = Gipskarton["rho"] * Gipskarton["c"] * S_z2d * Dicke_Gipskarton                  # Node 88 Capacity plasterboard roof Room 2
C[91] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_fd * Dicke_Hinterlüftung          # Node 92 Capacity ventilated cavity roof hallway
C[93] = WD_Dach["rho"] * WD_Dach["c"] * S_fd * Dicke_WD_Dach                            # Node 94 Capacity thermal insulation roof hallway
C[95] = Sparren["rho"] * Sparren["c"] * S_fd * Dicke_Sparren                            # Node 96 Capacity rafters roof hallway
C[97] = Gipskarton["rho"] * Gipskarton["c"] * S_fd * Dicke_Gipskarton                   # Node 98 Capacity plasterboard roof hallway
C[101] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_bd * Dicke_Hinterlüftung         # Node 102 Capacity ventilated cavity roof bathroom
C[103] = WD_Dach["rho"] * WD_Dach["c"] * S_bd * Dicke_WD_Dach                           # Node 104 Capacity thermal insulation roof bathroom
C[105] = Sparren["rho"] * Sparren["c"] * S_bd * Dicke_Sparren                           # Node 106 Capacity rafters roof bathroom
C[107] = Gipskarton["rho"] * Gipskarton["c"] * S_bd * Dicke_Gipskarton                  # Node 108 Capacity plasterboard roof bathroom
C[111] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_w_k_d_s * Dicke_Hinterlüftung    # Node 112 Capacity ventilated cavity roof Living room SOUTH
C[113] = WD_Dach["rho"] * WD_Dach["c"] * S_w_k_d_s * Dicke_WD_Dach                      # Node 114 Capacity thermal insulation roof Living room SOUTH
C[115] = Sparren["rho"] * Sparren["c"] * S_w_k_d_s * Dicke_Sparren                      # Node 116 Capacity rafters roof Living room SOUTH
C[117] = Gipskarton["rho"] * Gipskarton["c"] * S_w_k_d_s * Dicke_Gipskarton             # Node 118 Capacity plasterboard roof Living room SOUTH
C[121] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_w_k_d_n * Dicke_Hinterlüftung    # Node 122 Capacity ventilated cavity roof Living room NORTH
C[123] = WD_Dach["rho"] * WD_Dach["c"] * S_w_k_d_n * Dicke_WD_Dach                      # Node 124 Capacity thermal insulation roof Living room NORTH
C[125] = Sparren["rho"] * Sparren["c"] * S_w_k_d_n * Dicke_Sparren                      # Node 126 Capacity rafters roof Living room NORTH
C[127] = Gipskarton["rho"] * Gipskarton["c"] * S_w_k_d_n * Dicke_Gipskarton             # Node 128 Capacity plasterboard roof Living room NORTH
C[131] = Hinterlüftung["rho"] * Hinterlüftung["c"] * S_z1d * Dicke_Hinterlüftung        # Node 132 Capacity ventilated cavity roof Room 1
C[133] = WD_Dach["rho"] * WD_Dach["c"] * S_z1d * Dicke_WD_Dach                          # Node 134 Capacity thermal insulation roof Room 1
C[135] = Sparren["rho"] * Sparren["c"] * S_z1d * Dicke_Sparren                          # Node 136 Capacity rafters roof Room 1
C[137] = Gipskarton["rho"] * Gipskarton["c"] * S_z1d * Dicke_Gipskarton                 # Node 138 Capacity plasterboard roof Room 1




# Temperature source vector b
b = np.zeros(182)

b[0] = T_out
b[5] = T_out
b[10] = T_out
b[12] = T_out
b[13] = Tsp_Z2
b[23] = Tsp_WK_1
b[24] = Tsp_WK_2
b[25] = Tsp_WK_3
b[26] = T_out
b[31] = T_out
b[33] = T_out
b[34] = T_out
b[39] = T_out
b[41] = T_out
b[42] = T_out
b[43] = T_out
b[45] = T_out
b[47] = T_out
b[48] = T_out
b[50] = T_out
b[51] = T_out
b[61] = T_out
b[71] = T_out
b[73] = T_out
b[74] = T_out
b[79] = T_out
b[84] = Tsp_Bad
b[98] = Tsp_Z1
b[99] = T_out
b[101] = T_out
b[106] = T_out
b[116] = T_out
b[127] = T_out
b[138] = T_out
b[149] = T_out
b[160] = T_out
b[171] = T_out

# Flow-rate source vector f

f = np.zeros(n_nodes, dtype=float)                     # steady state

# Output vector y

y = np.zeros(n_nodes, dtype=float)                      # Temperatures
y[9] = 1                                                # Output: Air Temperature  Room 2
y[33] = 1                                               # Output: Air Temperature living room/kitchen
y[37] = 1                                               # Output: Air Temperature hallway
y[45] = 1                                               # Output: Air Temperature bathroom
y[64] = 1                                               # Output: Air Temperature Room 1


# Temperature vector in steady-state
θ = np.linalg.inv(A.T @ G_matrix @ A) @ (A.T @ G_matrix @ b + f)   # define θ


# Flow-rate vector in steady-state
q = G_matrix @ (-A @ θ + b)                                        # define q

# Matrix column and row names                                      # Names for the matrix columns and rows; otherwise the matrix output is not readable
nθ = 139                                                             # number of temperature nodes
θ = [f'θ{i}' for i in range(nθ)]
nq = 182                                                           # number of flow branches
q = [f'q{i}' for i in range(nq)]


# thermal circuit
A = pd.DataFrame(A, index=q, columns=θ)
G = pd.Series(G, index=q)
C = pd.Series(C, index=θ)
b = pd.Series(b, index=q)
f = pd.Series(f, index=θ)
y = pd.Series(y, index=θ)

TC = {"A": A,
      "G": G,
      "C": C,
      "b": b,
      "f": f,
      "y": y}

[As, Bs, Cs, Ds, us] = dm4bem.tc2ss(TC)                 # create state-space representation of the thermal circuit
#print(us)                                               # print input vector us

#Eigenvalues
λ = np.linalg.eigvals(As)                               # compute eigenvalues of the system matrix As
λ_stable = λ[np.real(λ) < 0]                            # Extract stable eigenvalues (negative real part) for stability analysis


# time step
Δtmax = 2 * np.min(-1. / np.real(λ_stable))             # max time step for stability of Euler explicit (first filters for eigenvalues with a negative real part)
dm4bem.print_rounded_time('Δtmax', Δtmax)               # print max time step for stability of Euler explicit
dt = dm4bem.round_time(Δtmax)                           # round time step to a convenient value (round down))
dm4bem.print_rounded_time('dt', dt)                     # print time step

#dt = 5.0    # time step in seconds                     # change time step  for testing purposes

# Settling time
t_settle = 4 * np.max(-1. / np.real(λ_stable))          # compute settling time (4 times the largest time constant)
dm4bem.print_rounded_time('t_settle', t_settle)         # print settling time

duration = np.ceil(t_settle / 3600) * 3600              # duration: next multiple of 3600 s that is larger than t_settle
dm4bem.print_rounded_time('duration', duration)         # print duration

# time vector
n = int(np.floor(duration / dt))                        # number of time steps
print(f"number of time steps = {n}")                    # print number of time steps

