## General imports ##
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import dm4bem

## Geometry ##
building_length = 14.0                                           #  Building length [m]
building_width = 8.0                                             #  Building width [m]
#h_total = 8.7                                                   #  Building height [m]
outer_concrete_wall_thickness = 0.3                              #  Thickness exterior wall concrete [m]
inner_concrete_wall_thickness = 0.2                              #  Thickness interior wall concrete [m]
wall_insulation_thickness = 0.1                                  #  Thickness insulation wall [m]
brick_thickness = 0.08                                           #  Thickness brick (roof) [m]
ventilated_cavity_thickness = 0.05                               #  Thickness ventilated_cavity (air)[m]
roof_insulation_thickness = 0.2                                  #  Thickness insulation roof [m]
plasterboard_thickness = 0.03                                    #  Thickness plasterboard (Gipskarton) [m]
rafter_thickness = 0.1                                           #  Thickness rafters (Sparen) [m]
glass_thickness = 0.05                                           #  Thickness glass (window)

door = 0.9 * 2.1                                                 #  Door [m²]

bathroom_length = 3.0                                                                    #  Bathroom length [m]
bathroom_width = 4.0                                                                     #  Bathroom width [m]
bathroom_mean_height = 3.455                                                             #  Mean bathroom height [m]
bathroom_exterior_wall_height = 2.3                                                      #  Height of the exterior walls in the bathroom
bathroom_indoor_wall_east_height = bathroom_mean_height                                  #  Mean height of the wall seperating bathroom and Room 1 
bathroom_indoor_wall_south_height = 4.6                                                  #  Height of the wall seperating bathroom and hallway                                
bathroom_exterior_wall_west_height = bathroom_mean_height                                #  Mean Height of the exterior wall bathroom west
bathroom_exterior_wall_north_height = 2.3                                                #  Height of the exterior wall bathroom north 
bathroom_floor_area = bathroom_length * bathroom_width                                   #  Bathroom area [m²]
bathroom_volume = bathroom_floor_area * bathroom_mean_height                             #  Bathroom volume [m³]
bathroom_window_area = 0.8 * 1.2                                                         #  Bathroom window area [m²]
bathroom_north_wall_area = bathroom_length * bathroom_exterior_wall_north_height - bathroom_window_area #  Bathroom north exterior wall area [m²]
bathroom_south_wall_area = bathroom_length * bathroom_indoor_wall_south_height - door    #  Bathroom south interior wall area [m²]
bathroom_east_wall_area = bathroom_width * bathroom_mean_height                          #  Bathroom east interior wall area [m²]
bathroom_west_wall_area = bathroom_width * bathroom_mean_height                          #  Bathroom west exterior wall area [m²]
bathroom_roof_area = bathroom_length * (bathroom_width / np.cos(np.deg2rad(30)))         #  Bathroom roof area [m²] (tilted 30°)

room1_length = 3.0                                                                       #  Room 1 length [m]
room1_width = 4.0                                                                        #  Room 1 width [m]
room1_mean_height = 3.45                                                                 #  Mean room 1 height [m]
room1_indoor_wall_east_height = room1_mean_height                                        #  Mean height of the wall seperating bathroom and Room 1 
room1_indoor_wall_west_height = room1_mean_height                                        #  Mean height of the wall seperating Room 1 and Living Room
room1_indoor_wall_south_height = 4.6                                                     #  Hight of the wall seperating Room 1 and hallway  
room1_exterior_wall_north_height = 2.3                                                   #  Hight of the exterior wall north Room 1  
room1_floor_area = room1_length * room1_width                                            #  Room 1 area [m²]
room1_volume = room1_floor_area * room1_mean_height                                      #  Room 1 volume [m³]
room1_window_area = 1.2 * 1.5                                                            #  Room 1 window area [m²]
room1_north_wall_area = room1_length * room1_exterior_wall_north_height - room1_window_area#  Area exterior wall Room 1 NORTH [m²]
room1_south_wall_area = room1_length * room1_indoor_wall_south_height - door             #  Area interior wall Room 1 SOUTH [m²]
room1_east_wall_area = room1_width * room1_mean_height                                   #  Area interior wall Room 1 EAST [m²]
room1_west_wall_area = room1_width * room1_mean_height                                   #  Area interior wall Room 1 WEST [m²]
room1_roof_area = room1_length * (room1_width / np.cos(np.deg2rad(30)))                  #  Room 1 roof area [m²] (tilted 30°)

hallway_length = 6.0                                                                     #  Hallway length [m]
hallway_width = 1.5                                                                      #  Hallway width [m]
hallway_mean_height = 4.18                                                               #  Mean hallway height [m]
hallway_exterior_wall_west_height = 4.2                                                  #  Mean height exterior wall west hallway 
hallway_indoor_wall_east_height = 4.2                                                    #  Mean height indoor wall east to living room
hallway_indoor_wall_north = 4.6                                                          #  Height indoor wall north to Room 1 and Bathroom
hallway_indoor_wall_south = 3.75                                                         #  Height indoor wall south to Room 2 
hallway_floor_area = hallway_length * hallway_width                                      #  Hallway area [m²]
hallway_volume = hallway_floor_area * hallway_mean_height                                #  Hallway volume [m³]
hallway_west_wall_area = hallway_width * hallway_exterior_wall_west_height               #  Area exterior wall Eingang hallway WEST [m²]
hallway_east_wall_area = hallway_width * hallway_indoor_wall_east_height - door          #  Area interior wall Eingang hallway EAST [m²]
hallway_south_wall_area = hallway_length * hallway_indoor_wall_south - door              #  Area interior wall Eingang hallway SOUTH [m²]
hallway_north_wall_area = hallway_length * hallway_indoor_wall_north - 2*door            #  Area interior wall Eingang hallway NORTH [m²]
hallway_roof_area = hallway_length * (hallway_width / np.cos(np.deg2rad(30)))            #  Hallway roof area [m²] (tilted 30°)

room2_length = 6.0                                                                       #  Room 2 length [m]
room2_width = 2.5                                                                        #  Room 2 width [m]
room2_mean_height = 3.02                                                                 #  Mean room 2 height [m]
room2_indoor_wall_north = 3.75                                                           #  Height Room 2 North to hallway
room2_indoor_wall_east = room2_mean_height                                               #  Mean Height Room2 indoor wall east 
room2_exterior_wall_west = room2_mean_height                                             #  Mean height Room2 exterior wall west
room2_exterior_wall_south = 2.3                                                          #  Height Room 2 exterior wall south   
room2_floor_area = room2_length * room2_width                                            #  Room 2 area [m²]
room2_volume = room2_floor_area * room2_mean_height                                      #  Room 2 volume [m³]
room2_window_area = 1.2 * 1.5                                                            #  Room 2 window area [m²]
room2_west_wall_area = room2_width * room2_mean_height                                   #  Area exterior wall Room 2 WEST [m²]
room2_east_wall_area = room2_width * room2_mean_height                                   #  Area interior wall Room 2 EAST [m²]
room2_south_wall_area = room2_length * room2_exterior_wall_south - room2_window_area     #  Area exterior wall Room 2 SOUTH [m²]
room2_north_wall_area = room2_length * room2_indoor_wall_north - door                    #  Area interior wall Room 2 NORTH [m²]
room2_roof_area = room2_length * (room2_width / np.cos(np.deg2rad(30)))                  #  Room 2 roof area [m²] (tilted 30°)

living_kitchen_length = 8.0                                                              #  Living room/kitchen length [m]
living_kitchen_width = 9.0                                                               #  Living room/kitchen width [m]
living_kitchen_mean_height = 3.45                                                        #  Mean living room/kitchen height [m]
living_kitchen_east_wall = living_kitchen_mean_height                                    #  Mean height exterior wall east Living
living_kitchen_west_wall = living_kitchen_mean_height                                    #  Mean height inside wall east Living
living_kitchen_north_wall = 2.3                                                          #  Height exterior wall north living
living_kitchen_south_wall = 2.3                                                          #  Height exterioe wall south living 
living_kitchen_floor_area = living_kitchen_length * living_kitchen_width                 #  Living room/kitchen area [m²]
living_kitchen_volume = living_kitchen_floor_area * living_kitchen_mean_height           #  Living room/kitchen volume [m³]
living_kitchen_window1_area = 2.4 * 1.5                                                  #  Living room/kitchen area window[m²]
living_kitchen_window2_area = 1.2 * 1.5                                                  #  Living room/kitchen area window[m²]
living_kitchen_window3_area = 1.2 * 1.5                                                  #  Living room/kitchen area window[m²]
living_kitchen_window4_area = 1.2 * 1.5                                                  #  Living room/kitchen area window[m²]
living_kitchen_window5_area = 1.2 * 1.5                                                  #  Living room/kitchen area window[m²]
living_kitchen_roof_area = living_kitchen_length * (living_kitchen_width / np.cos(np.deg2rad(30)))              #  Living room/kitchen roof area [m²] (tilted 30°)
living_kitchen_north_roof_area = living_kitchen_length * (living_kitchen_width / np.cos(np.deg2rad(30)))/2      #  Living room/kitchen roof area NORTH/SOUTH [m²] (tilted 30°)
living_kitchen_south_roof_area = living_kitchen_length * (living_kitchen_width / np.cos(np.deg2rad(30)))/2      #  Living room/kitchen roof area NORTH/SOUTH [m²] (tilted 30°)
living_kitchen_north_wall_area = living_kitchen_width * living_kitchen_north_wall- living_kitchen_window1_area                                     #  Area exterior wall Living room/kitchen NORTH [m²]
living_kitchen_south_wall_area = living_kitchen_width * living_kitchen_south_wall - living_kitchen_window2_area - living_kitchen_window3_area       #  Area exterior wall Living room/kitchen SOUTH [m²]
living_kitchen_east_wall_area = living_kitchen_length * living_kitchen_mean_height - living_kitchen_window4_area - living_kitchen_window5_area       #  Area exterior wall Living room/kitchen EAST [m²]
living_kitchen_west_wall_area = living_kitchen_length * living_kitchen_mean_height - door                                                            #  Area interior wall Living room/kitchen WEST [m²]

## Materials and coefficients ##
concrete = dict(lambda_=1.7, rho=2300, c=880)                        #  concrete
insulation = dict(lambda_=0.04, rho=30, c=1400)                      #  insulation
glass = dict(lambda_=1.0, rho=2500, c=750)                           #  glass
air = dict(lambda_=0.026, rho=1.2, c=1005)                           #  air
brick = dict(lambda_=0.8, rho=1800, c=840)                           #  brick
ventilated_cavity = dict(lambda_=0.02, rho=1.2, c=1005)              #  ventilated_cavity
roof_insulation = dict(lambda_=0.04, rho=30, c=1400)                 #  insulation roof
plasterboard = dict(lambda_=0.16, rho=800, c=1000)                   #  plasterboard (Gipskarton)
rafters = dict(lambda_=0.13, rho=600, c=1600)                        #  rafters (Sparren)

h_conv = 7.7                                                      #  Convection coefficient [W/m²K]  (dm4bem Vertical Indoor surface)
h_out = 25.0                                                      #  Outdoor convection coefficient [W/m²K]
window_ACH = 0.5                                                  #  Air change rate [1/h]
door_ACH = 0.5                                                    #  Air change rate [1/h]


#Heating/Cooling
Kp = 0                                                        # Heating [W/K]


## Parameter ##
outdoor_temperature = 0                  # Outdoor Temperature 
room2_setpoint = 20                      # Setpoint temperature Room 2
living_kitchen_setpoint1 = 20            # Setpoint temperature Living room 1
living_kitchen_setpoint2 = 20            # Setpoint temperature Living room 2
living_kitchen_setpoint3 = 20            # Setpoint temperature Living room 3
bathroom_setpoint = 20                   # Setpoint temperature bathroom
room1_setpoint = 20                      # Setpoint temperature Room 1


## Thermal circuit ##
# nodes (155) branches (198)
A = np.zeros([198, 155])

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
A[10, 140], A[10, 8] = -1, 1     # branch 11: theta 141 -> theta_9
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
A[31,154], A[31,20] = -1, 1     # branch 32: theta 155 -> theta_21
A[32,20], A[32,33] = -1, 1      # branch 33: theta_21 -> theta_34
A[33,33] = 1                    # branch 34: -> theta_34
A[34,21] = 1                    # branch 35: -> theta_22
A[115,21], A[115,78] = -1, 1    # branch 115: theta_22 -> theta_79
A[35,78], A[35,22] = -1, 1      # branch 36: theta_79 -> theta_23
A[36,22], A[36,23] = -1, 1      # branch 37: theta_23 -> theta_24
A[37,23], A[37,24] = -1, 1      # branch 38: theta_24 -> theta_25
A[38,24], A[38,33] = -1, 1      # branch 39: theta_25 -> theta_34
A[39,152], A[39,25] = -1, 1     # branch 40: theta 153 -> theta_26
A[40,25], A[40,33] = -1, 1      # branch 41: theta_26 -> theta_34
A[41,33] = 1                    # branch 42: -> theta_34
A[42,33] = 1                    # branch 43: -> theta_34
A[43,150], A[43,26] = -1, 1     # branch 44: theta 151 -> theta_27
A[44,26], A[44,33] = -1, 1      # branch 45: theta_27 -> theta_34
A[45,148], A[45,27] = -1, 1     # branch 46: theta 149 -> theta_28
A[46,27], A[46,33] = -1, 1      # branch 47: theta_28 -> theta_34
A[47,33] = 1                    # branch 48: -> theta_34
A[48,146], A[48,28] = -1, 1     # branch 49: theta 147 -> theta_29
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
A[71,141] = 1                   # branch 72: -> theta_142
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
A[101,144], A[101,65] = -1, 1   # branch 102: theta 145-> theta_66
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
A[182,139] = 1                  # branch 183: -> theta 140
A[183,139], A[183,140] = -1, 1  # branch 184: theta 140 -> theta 141
A[184,141], A[184,142] = -1, 1  # branch 185: theta 142 -> theta 143
A[185,142], A[185,46] = -1, 1   # branch 186: theta 143 -> theta 47
A[186,143] = 1                  # branch 187: -> theta 187 
A[187,143], A[187,144] = -1, 1  # branch 188: theta 144 -> theta 145
A[188,145] = 1                  # branch 189: -> theta 146
A[189,145], A[189,146] = -1, 1  # branch 190: theta 146 -> theta 147
A[190,147] = 1                  # branch 191: -> theta 148
A[191,147], A[191,148] = -1, 1  # branch 192: theta 148 -> theta 149
A[192,149] = 1                  # branch 193: -> theta 150
A[193,149], A[193,150] = -1, 1  # branch 194: theta 150 -> theta 151
A[194,151] = 1                  # branch 195: -> thetta 152
A[195,151], A[195,152] = -1, 1  # branch 196: theta 152 -> theta 153
A[196,153] = 1                  # branch 197: -> theta 154
A[197,153], A[197,154] = -1, 1  # branch 198: theta 154 -> theta 155

number_of_nodes = A.shape[1]            # Number of thermal nodes




# Conductance matrix G

G = np.zeros([198])  # 198 branches
G[0] = h_out * room2_west_wall_area                                                                             # Conductance 1; Convection Room 2 to outdoor air WEST
G[1] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * room2_west_wall_area                         # Conductance 2; Conduction Room 2 outer concrete wall WEST
G[2] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * room2_west_wall_area                         # Conductance 3; Conduction Room 2 outer concrete wall WEST
G[3] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room2_west_wall_area                           # Conductance 4; Conduction Room 2 inner insulation WEST
G[107] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room2_west_wall_area                         # Conductance 108; Conduction Room 2 inner insulation WEST
G[4] = h_conv * room2_west_wall_area                                                                            # Conductance 5; Convection Room 2 to indoor air WEST
G[5] = h_out * room2_south_wall_area                                                                            # Conductance 6; Convection Room 2 to outdoor air SOUTH
G[6] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * room2_south_wall_area                        # Conductance 7; Conduction Room 2 outer concrete wall SOUTH
G[7] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * room2_south_wall_area                        # Conductance 8; Conduction Room 2 inner concrete wall SOUTH
G[108] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room2_south_wall_area                        # Conductance 109; Conduction Room 2 inner insulation SOUTH
G[8] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room2_south_wall_area                          # Conductance 9; Conduction Room 2 outer insulation SOUTH
G[9] = h_conv *room2_south_wall_area                                                                            # Conductance 10; Convection Room 2 to indoor air SOUTH
G[10] = glass["lambda_"] / (glass_thickness / 2) * room2_window_area                                            # Conductance 11; Conduction inner layer glass window room2
G[11] = h_conv * room2_window_area                                                                              # Conductance 12; Convection window room 2 to indoor air
G[12] = air["rho"] * air["c"] * window_ACH/ 3600 * room2_volume                                                 # Conductance 13; Advektion/Infiltration Window Room 2 SOUTH
G[13] = Kp                                                                                                      # Conductance 14; HVAC Room 2
G[14] = h_conv * room2_north_wall_area                                                                          # Conductance 15; Convection hallway to Room 2
G[15] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room2_north_wall_area                       # Conductance 16; Conduction hallway to Room 2
G[16] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room2_north_wall_area                       # Conductance 17; Room 2 to hallway
G[17] = h_conv * room2_north_wall_area                                                                          # Conductance 18; Convection Room 2 to hallway
G[18] = air["rho"] * air["c"] * door_ACH/ 3600 * room2_volume                                                   # Conductance 19; Advektion/Infiltration Door Room 2 to hallway ##### door open ####
G[19] = h_conv * room2_east_wall_area                                                                           # Conductance 20; Convection Living room to Room 2
G[20] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room2_east_wall_area                        # Conductance 21; Conduction Living room to Room 2
G[21] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room2_east_wall_area                        # Conductance 22; Room 2 to Living room
G[22] = h_conv * room2_east_wall_area                                                                           # Conductance 23; Convection Room 2 to Living room
G[23] = Kp                                                                                                      # Conductance 24; HVAC Living room 1
G[24] = Kp                                                                                                      # Conductance 25; HVAC Living room 2
G[25] = Kp                                                                                                      # Conductance 26; HVAC Living room 3
G[26] = h_out * living_kitchen_north_wall_area                                                                  # Conductance 27; Convection Living room to outdoor air NORTH
G[114] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_north_wall_area             # Conductance 115; Conduction Living room outer concrete wall NORTH
G[27] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_north_wall_area              # Conductance 29; Conduction Living room inner concrete wall NORTH
G[28] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_north_wall_area                # Conductance 30; Conduction Living room inner insulation NORTH
G[29] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_north_wall_area                # Conductance 31; Conduction Living room outer insulation NORTH
G[30] = h_conv * living_kitchen_north_wall_area                                                                 # Conductance 31; Convection Living room to indoor air NORTH
G[31] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window1_area                                  # Conductance 32; Convection Window 1 Living room/kitchen NORTH
G[32] = h_conv * living_kitchen_window1_area                                                                    # Conductance 33; Convection window 1 to indoor air (Living room/kitchen) NORTH
G[33] = air["rho"] * air["c"] * window_ACH/ 3600 * living_kitchen_volume                                        # Conductance 34; Advektion/Infiltration Window 1 Living room/kitchen NORTH
G[34] = h_out * living_kitchen_east_wall_area                                                                   # Conductance 35; Convection Living room to outdoor air EAST
G[115] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_east_wall_area              # Conductance 116; Conduction Living room outer concrete wall EAST
G[35] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_east_wall_area               # Conductance 36; Conduction Living room inner concrete wall EAST
G[36] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_east_wall_area                 # Conductance 37; Conduction Living room outer insulation EAST
G[37] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_east_wall_area                 # Conductance 38; Conduction Living room inner insulation EAST
G[38] = h_conv * living_kitchen_east_wall_area                                                                  # Conductance 39; Convection Living room to indoor air EAST
G[39] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window2_area                                  # Conductance 40; Conduction inner layer Window 2 Living room/kitchen EAST
G[40] = h_conv * living_kitchen_window2_area                                                                    # Conductance 41; Convection window 2 to indoor air (Living room/kitchen) EAST
G[41] = air["rho"] * air["c"] * window_ACH/ 3600 * living_kitchen_volume                                        # Conductance 42; Advektion/Infiltration Window 2 Living room/kitchen EAST
G[42] = air["rho"] * air["c"] * window_ACH/ 3600 * living_kitchen_volume                                        # Conductance 43; Advektion/Infiltration Window 3 Living room/kitchen EAST
G[43] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window3_area                                  # Conductance 44; Convection Window 3 Living room/kitchen EAST
G[44] = h_conv * living_kitchen_window3_area                                                                    # Conductance 45; Convection window 3 to indoor air (Living room/kitchen) EAST
G[45] = glass["lambda_"] / (glass_thickness / 2) *living_kitchen_window4_area                                   # Conductance 46; Convection Window 4 Living room/kitchen SOUTH
G[46] = h_conv * living_kitchen_window4_area                                                                    # Conductance 47; Convection window 4 to indoor air (Living room/kitchen) SOUTH
G[47] = air["rho"] * air["c"] * window_ACH/ 3600 * living_kitchen_volume                                        # Conductance 48; Advektion/Infiltration Window 4 Living room/kitchen SOUTH
G[48] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window5_area                                  # Conductance 49; Conduction inner layer window 5 Living room/kitchen SOUTH
G[49] = h_conv * living_kitchen_window5_area                                                                    # Conductance 50; Convection Window 5 to indoor air (Living room/kitchen) SOUTH
G[50] = air["rho"] * air["c"] * window_ACH/ 3600 * living_kitchen_volume                                        # Conductance 51; Advektion/Infiltration Window 5 Living room/kitchen SOUTH
G[51] = h_out * living_kitchen_south_wall_area                                                                  # Conductance 52; Convection Living room to outdoor air SOUTH
G[52] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_south_wall_area              # Conductance 53; Conduction Living room outer concrete wall SOUTH
G[53] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * living_kitchen_south_wall_area              # Conductance 54; Conduction Living room inner concrete wall SOUTH
G[113] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_south_wall_area               # Conductance 114; Conduction Living room outer insulation SOUTH
G[54] = insulation["lambda_"] / (wall_insulation_thickness / 2) * living_kitchen_south_wall_area                # Conductance 55; Conduction Living room  inner insulation SOUTH
G[55] = h_conv * living_kitchen_south_wall_area                                                                 # Conductance 56; Convection Living room to indoor air SOUTH
G[56] = h_conv * hallway_east_wall_area                                                                         # Conductance 57; Convection hallway to Living room/kitchen
G[57] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * hallway_east_wall_area                      # Conductance 58; Conduction hallway to Living room/kitchen
G[58] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * hallway_east_wall_area                      # Conductance 59; Conduction Living room/kitchen to hallway
G[59] = h_conv * hallway_east_wall_area                                                                         # Conductance 60; Convection Living room/kitchen to hallway
G[60] = air["rho"] * air["c"] * door_ACH/ 3600 * living_kitchen_volume                                          # Conductance 61; Advektion/Infiltration Door Living room/kitchen to hallway ##### door open ####
G[61] = h_out * hallway_west_wall_area                                                                          # Conductance 62; Convection hallway to outdoor air WEST
G[62] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * hallway_west_wall_area                      # Conductance 63; Conduction hallway outer concrete wall WEST
G[63] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * hallway_west_wall_area                      # Conductance 64; Conduction hallway inner concrete wall WEST
G[64] = insulation["lambda_"] / (wall_insulation_thickness / 2) * hallway_west_wall_area                        # Conductance 65; Conduction hallway outer insulation WEST
G[109] = insulation["lambda_"] / (wall_insulation_thickness / 2) * hallway_west_wall_area                       # Conductance 110; Conduction hallway inner insulation WEST
G[65] = h_conv * hallway_west_wall_area                                                                         # Conductance 66; Convection hallway to indoor air WEST
G[66] = h_conv * bathroom_north_wall_area                                                                       # Conductance 67; Convection hallway to bathroom
G[67] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * bathroom_north_wall_area                    # Conductance 68; Conduction hallway to bathroom
G[68] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * bathroom_north_wall_area                    # Conductance 69; Conduction bathroom to hallway
G[69] = h_conv * bathroom_north_wall_area                                                                       # Conductance 70; Convection bathroom to hallway
G[70] = air["rho"] * air["c"] * door_ACH/ 3600 * bathroom_volume                                                # Conductance 71; Advektion/Infiltration Door hallway to bathroom ##### door open ####
G[71] = h_out * bathroom_window_area                                                                            # Conductance 72; Outdoor convection window bathroom
G[72] = h_conv * bathroom_window_area                                                                           # Conductance 73; Convection window bathroom to indoor air (bathroom) NORTH
G[73] = air["rho"] * air["c"] * window_ACH/ 3600 * bathroom_volume                                               # Conductance 74; Advektion/Infiltration Window bathroom NORTH    
G[74] = h_out * bathroom_north_wall_area                                                                        # Conductance 75; Convection Wall bathroom to outdoor air NORTH
G[75] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * bathroom_north_wall_area                    # Conductance 76; Conduction bathroom outer concrete wall NORTH
G[76] = concrete["lambda_" ] / (outer_concrete_wall_thickness / 2) * bathroom_north_wall_area                   # Conductance 77; Conduction bathroom inner concrete wall NORTH
G[110] = insulation["lambda_"] / (wall_insulation_thickness / 2) * bathroom_north_wall_area                     # Conductance 111; Conduction bathroom outer insulation NORTH
G[77] = insulation["lambda_"] / (wall_insulation_thickness / 2) * bathroom_north_wall_area                      # Conductance 78; Conduction bathroom inner insulation NORTH
G[78] = h_conv * bathroom_north_wall_area                                                                       # Conductance 79; Convection bathroom to indoor air NORTH
G[79] = h_out * bathroom_west_wall_area                                                                         # Conductance 80; Convection Wall bathroom to outdoor air WEST
G[80] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * bathroom_west_wall_area                     # Conductance 81; Conduction bathroom outer concrete wall WEST
G[81] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2) * bathroom_west_wall_area                     # Conductance 82; Conduction bathroom inner concrete wall WEST
G[111] = insulation["lambda_"] / (wall_insulation_thickness / 2) * bathroom_west_wall_area                      # Conductance 112; Conduction bathroom outer insulation WEST
G[82] = insulation["lambda_"] / (wall_insulation_thickness / 2) * bathroom_west_wall_area                       # Conductance 83; Conduction bathroom inner insulation WEST
G[83] = h_conv * bathroom_west_wall_area                                                                        # Conductance 84; Convection BAdezimmer to indoor air WEST
G[84] = Kp                                                                                                      # Conductance 85; HVAC bathroom
G[85] = h_conv * bathroom_east_wall_area                                                                        # Conductance 86; Convection from Room 1 to bathroom
G[86] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * bathroom_east_wall_area                     # Conductance 87; Conduction from Room 1 to bathroom
G[87] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room1_west_wall_area                        # Conductance 88; Conduction from bathroom to Room 1
G[88] = h_conv * room1_west_wall_area                                                                           # Conductance 89; Convection from bathroom to Room 1
G[89] = air["rho"] * air["c"] * window_ACH/ 3600 * hallway_volume                                               # Conductance 90; Advektion/Infiltration Door Room 1 -hallway ### door open ### 
G[90] = h_conv * room1_south_wall_area                                                                          # Conductance 91; Convection Room 1 to hallway
G[91] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2 ) * room1_south_wall_area                      # Conductance 92; Conduction Room 1 to hallway
G[92] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2) * room1_south_wall_area                       # Conductance 93; Conduction hallway to Room 1
G[93] = h_conv * room1_south_wall_area                                                                          # Conductance 94; Convection hallway to Room 1
G[94] = h_conv * room1_east_wall_area                                                                           # Conductance 95; Convection Room 1 to Living room
G[95] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2 ) * room1_east_wall_area                       # Conductance 96; Conduction Room 1 to Living room
G[96] = concrete["lambda_"] / (inner_concrete_wall_thickness / 2 ) * room1_east_wall_area                       # Conductance 97; Conduction Living room to Room 1
G[97] = h_conv * room1_east_wall_area                                                                           # Conductance 98; Convection Living room to Room 1
G[98] = Kp                                                                                                      # Conductance 99; HVAC Room 1
G[99] = air["rho"] * air["c"] * window_ACH/ 3600 * room1_volume                                                 # Conductance 100; Advektion/Infiltration Window Room 1
G[101] = glass["lambda_"] / (glass_thickness / 2) * room1_window_area                                           # Conductance 101; Conduction inner layer Window Room 1 NORTH 
G[100] = h_conv * room1_window_area                                                                             # Conductance 102; Convection window Room 1 to indoor air (Room 1) NORTH
G[102] = h_conv * room1_north_wall_area                                                                         # Conductance 103; Convection Room 1 to indoor Air NORTH
G[105] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2 ) * room1_north_wall_area                     # Conductance 105; Conduction Room 1 outer concrete wall NORTH
G[104] = concrete["lambda_"] / (outer_concrete_wall_thickness / 2 ) * room1_north_wall_area                     # Conductance 106; Conduction Room 1 inner concrete wall NORTH
G[112] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room1_north_wall_area                        # Conductance 113; Conduction Room 1 outer insulation NORTH
G[103] = insulation["lambda_"] / (wall_insulation_thickness / 2) * room1_north_wall_area                        # Conductance 104; Conduction Room 1 innerinsulation NORTH
G[106] = h_out * room1_north_wall_area                                                                          # Conductance 107; Convection Room 1 Wall to outdoor air
G[116] = h_out * room2_roof_area                                                                                # Conductance 117; Convection Roof outside Room 2                                                           # Conductance 116; Convection Room 2 Wall to outdoor air
G[117] = brick["lambda_"] / (brick_thickness) * room2_roof_area                                                 # Conductance 118; Conduction Roof outside Room 2 brick
G[118] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * room2_roof_area                     # Conductance 119; Conduction Roof outside Room 2 ventilated_cavity
G[119] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * room2_roof_area                     # Conductance 120; Conduction Roof inside Room 2 ventilated_cavity
G[120] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * room2_roof_area                         # Conductance 121; Conduction Roof outside Room 2 WD roof
G[121] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * room2_roof_area                         # Conductance 122; Conduction Roof inside Room 2 WD roof
G[122] = rafters["lambda_"] / (rafter_thickness / 2) * room2_roof_area                                          # Conductance 123; Conduction Roof outside Room 2 rafters
G[123] = rafters["lambda_"] / (rafter_thickness / 2) * room2_roof_area                                          # Conductance 124; Conduction Roof inside Room 2 rafters
G[124] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * room2_roof_area                               # Conductance 125; Conduction Roof outside Room 2 plasterboard
G[125] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * room2_roof_area                               # Conductance 126; Conduction Roof inside Room 2 plasterboard
G[126] = h_conv * room2_roof_area                                                                               # Conductance 127; Convection Roof inside Room 2 to indoor air
G[127] = h_out * hallway_roof_area                                                                              # Conductance 128; Convection Roof outside hallway
G[128] = brick["lambda_"] / (brick_thickness) * hallway_roof_area                                               # Conductance 129; Conduction Roof outside hallway brick
G[129] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * hallway_roof_area                   # Conductance 130; Conduction Roof outside hallway ventilated_cavity
G[130] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * hallway_roof_area                   # Conductance 131; Conduction Roof inside hallway ventilated_cavity
G[131] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * hallway_roof_area                       # Conductance 132; Conduction Roof outside hallway WD roof
G[132] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * hallway_roof_area                       # Conductance 133; Conduction Roof inside hallway WD roof
G[133] = rafters["lambda_"] / (rafter_thickness / 2) * hallway_roof_area                                        # Conductance 134; Conduction Roof outside hallway rafters
G[134] = rafters["lambda_"] / (rafter_thickness / 2) * hallway_roof_area                                        # Conductance 135; Conduction Roof inside hallway rafters
G[135] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * hallway_roof_area                             # Conductance 136; Conduction Roof outside hallway plasterboard
G[136] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * hallway_roof_area                             # Conductance 137; Conduction Roof inside hallway plasterboard
G[137] = h_conv * hallway_roof_area                                                                             # Conductance 138; Convection Roof inside hallway to indoor air
G[138] = h_out * bathroom_roof_area                                                                             # Conductance 139; Convection Roof outside bathroom
G[139] = brick["lambda_"] / (brick_thickness) * bathroom_roof_area                                              # Conductance 140; Conduction Roof outside bathroom brick
G[140] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * bathroom_roof_area                  # Conductance 141; Conduction Roof outside bathroom ventilated_cavity
G[141] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * bathroom_roof_area                  # Conductance 142; Conduction Roof inside bathroom ventilated_cavity
G[142] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * bathroom_roof_area                      # Conductance 143; Conduction Roof outside bathroom WD roof
G[143] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * bathroom_roof_area                      # Conductance 144; Conduction Roof inside bathroom WD roof
G[144] = rafters["lambda_"] / (rafter_thickness / 2) * bathroom_roof_area                                       # Conductance 145; Conduction Roof outside bathroom rafters
G[145] = rafters["lambda_"] / (rafter_thickness / 2) * bathroom_roof_area                                       # Conductance 146; Conduction Roof inside bathroom rafters
G[146] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * bathroom_roof_area                            # Conductance 147; Conduction Roof outside bathroom plasterboard
G[147] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * bathroom_roof_area                            # Conductance 148; Conduction Roof inside bathroom plasterboard
G[148] = h_conv * bathroom_roof_area                                                                            # Conductance 149; Convection Roof inside bathroom to indoor air
G[149] = h_out * living_kitchen_south_roof_area                                                                 # Conductance 150; Convection Roof outside Living room/kitchen SOUTH
G[150] = brick["lambda_"] / (brick_thickness) * living_kitchen_south_roof_area                                  # Conductance 151; Conduction Roof outside Living room/kitchen SOUTH brick
G[151] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * living_kitchen_south_roof_area      # Conductance 152; Conduction Roof outside Living room/kitchen SOUTH ventilated_cavity
G[152] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * living_kitchen_south_roof_area      # Conductance 153; Conduction Roof inside Living room/kitchen SOUTH ventilated_cavity
G[153] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * living_kitchen_south_roof_area          # Conductance 154; Conduction Roof outside Living room/kitchen SOUTH WD roof
G[154] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * living_kitchen_south_roof_area          # Conductance 155; Conduction Roof inside Living room/kitchen SOUTH WD roof
G[155] = rafters["lambda_"] / (rafter_thickness / 2) * living_kitchen_south_roof_area                           # Conductance 156; Conduction Roof outside Living room/kitchen SOUTH rafters
G[156] = rafters["lambda_"] / (rafter_thickness / 2) * living_kitchen_south_roof_area                           # Conductance 157; Conduction Roof inside Living room/kitchen SOUTH rafters
G[157] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * living_kitchen_south_roof_area                # Conductance 158; Conduction Roof outside Living room/kitchen SOUTH plasterboard
G[158] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * living_kitchen_south_roof_area                # Conductance 159; Conduction Roof inside Living room/kitchen SOUTH plasterboard
G[159] = h_conv * living_kitchen_south_roof_area                                                                # Conductance 160; Convection Roof inside Living room/kitchen SOUTH to indoor air
G[160] = h_out * living_kitchen_north_roof_area                                                                 # Conductance 161; Convection Roof outside Living room/kitchen NORTH
G[161] = brick["lambda_"] / (brick_thickness) * living_kitchen_north_roof_area                                  # Conductance 162; Conduction Roof outside Living room/kitchen NORTH brick
G[162] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * living_kitchen_north_roof_area      # Conductance 163; Conduction Roof outside Living room/kitchen NORTH ventilated_cavity
G[163] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * living_kitchen_north_roof_area      # Conductance 164; Conduction Roof inside Living room/kitchen NORTH ventilated_cavity
G[164] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * living_kitchen_north_roof_area          # Conductance 165; Conduction Roof outside Living room/kitchen NORTH WD roof
G[165] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * living_kitchen_north_roof_area          # Conductance 166; Conduction Roof inside Living room/kitchen NORTH WD roof
G[166] = rafters["lambda_"] / (rafter_thickness / 2) * living_kitchen_north_roof_area                           # Conductance 167; Conduction Roof outside Living room/kitchen NORTH rafters
G[167] = rafters["lambda_"] / (rafter_thickness / 2) * living_kitchen_north_roof_area                           # Conductance 168; Conduction Roof inside Living room/kitchen NORTH rafters
G[168] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * living_kitchen_north_roof_area                # Conductance 169; Conduction Roof inside Living room/kitchen NORTH plasterboard
G[169] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * living_kitchen_north_roof_area                # Conductance 170; Convection Roof inside Living room/kitchen NORTH to indoor air
G[170] = h_conv * living_kitchen_north_roof_area                                                                               # Conductance 171; Convection Roof inside Living room/kitchen NORTH to indoor air
G[171] = h_out * room1_roof_area                                                                                # Conductance 172; Convection Roof outside Room 1 NORTH
G[172] = brick["lambda_"] / (brick_thickness) * room1_roof_area                                                 # Conductance 173; Conduction Roof outside Room 1 NORTH brick
G[173] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * room1_roof_area                     # Conductance 174; Conduction Roof outside Room 1 NORTH ventilated_cavity
G[174] = ventilated_cavity["lambda_"] / (ventilated_cavity_thickness / 2) * room1_roof_area                     # Conductance 175; Conduction Roof inside Room 1 NORTH ventilated_cavity
G[175] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * room1_roof_area                         # Conductance 176; Conduction Roof outside Room 1 NORTH WD roof
G[176] = roof_insulation["lambda_"] / (roof_insulation_thickness / 2) * room1_roof_area                         # Conductance 177; Conduction Roof inside Room 1 NORTH WD roof
G[177] = rafters["lambda_"] / (rafter_thickness / 2) * room1_roof_area                                          # Conductance 178; Conduction Roof outside Room 1 NORTH rafters
G[178] = rafters["lambda_"] / (rafter_thickness / 2) * room1_roof_area                                          # Conductance 179; Conduction Roof inside Room 1 NORTH rafters
G[179] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * room1_roof_area                               # Conductance 180; Conduction Roof inside Room 1 NORTH plasterboard
G[180] = plasterboard["lambda_"] / (plasterboard_thickness / 2) * room1_roof_area                               # Conductance 181; Convection Roof inside Room 1 NORTH to indoor air
G[181] = h_conv * room1_roof_area                                                                               # Conductance 182; Convection Roof inside Room 1 NORTH to indoor air
G[182] = h_out * room2_window_area                                                                              # Conductance 183; Convecton Outdoor air to outside window Room 2
G[183] = glass["lambda_"] / (glass_thickness / 2) * room2_window_area                                           # Conductance 184; Conduction outer layer glass windoe Room 2
G[184] = glass["lambda_"] / (glass_thickness / 2) * bathroom_window_area                                        # Conductance 185; Conduction innner layer glass window bathroom
G[185] = glass["lambda_"] / (glass_thickness / 2) * bathroom_window_area                                        # Conductance 186; Conduction outer layer glass window bathroom
G[186] = h_out * room1_window_area                                                                              # Conductance 187; Convection outdoor air to outter layer glass window room 1
G[187] = glass["lambda_"] / (glass_thickness / 2) * room1_window_area                                           # Conductance 188; Conduction outer layer window room 1
G[188] = h_out * living_kitchen_window5_area                                                                    # Conductance 189; Convection Outdoor air to glass window 5 Living room
G[189] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window5_area                                 # Conductance 190; Conduction outter layer window 5 living room
G[190] = h_out * living_kitchen_window4_area                                                                    # Conductance 191; Convection outdoor air to glass window 4 living room
G[191] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window4_area                                 # Conductance 192; Conduction outter layer window 4 living room
G[192] = h_out * living_kitchen_window3_area                                                                    # Conductance 193; Convection outdoor air to glass window 3 living room
G[193] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window3_area                                 # Conductance 194; Conduction outter layer window 3 living room    
G[194] = h_out * living_kitchen_window2_area                                                                    # Conductance 195; Convection outdoor air to glass window 2 living room
G[195] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window2_area                                 # Conductance 196; Conduction outter layer window 2 living room
G[196] = h_out * living_kitchen_window1_area                                                                    # Conductance 197; Convection outdoor air to glass window 1 living room
G[197] = glass["lambda_"] / (glass_thickness / 2) * living_kitchen_window1_area                                 # Conductance 198; Conduction outter layer window 1 living room



conductance_matrix = np.diag(G)


# Capacity Matrix C
C = np.zeros(155)

C[1] = concrete["rho"] * concrete["c"] * room2_west_wall_area * outer_concrete_wall_thickness                              # Node 2 Capacity Outdoor Wall Room 2 Concrete WEST
C[5] = concrete["rho"] * concrete["c"] * room2_south_wall_area * outer_concrete_wall_thickness                             # Node 6 Capacity Outdoor Wall Room 2 Concrete SOUTH
C[9] = air["rho"] * air["c"] * room2_volume                                                                                # Node 10 Capacity Air Room 2
C[11] = concrete["rho"] * concrete["c"] * room1_north_wall_area * inner_concrete_wall_thickness                            # Node 12 Capacity Indoor Wall Room 2 North
C[15] = concrete["rho"] * concrete["c"] * room2_east_wall_area * inner_concrete_wall_thickness                             # Node 16 Capacity Indoor Wall hallway Concrete Room 2 EAST
C[18] = insulation["rho"] * insulation["c"] * living_kitchen_north_wall_area * wall_insulation_thickness                   # Node 19 Capacity Outdoor Wall Living room Insulation NORTH
C[24] = insulation["rho"] * insulation["c"] * living_kitchen_east_wall_area * wall_insulation_thickness                    # Node 25 Capacity Outdoor Wall Living room Insulation EAST
C[30] = insulation["rho"] * insulation["c"] * living_kitchen_south_wall_area * wall_insulation_thickness                   # Node 31 Capacity Outdoor Wall Living room Insulation SOUTH
C[31] = concrete["rho"] * concrete["c"] * living_kitchen_south_wall_area * outer_concrete_wall_thickness                   # Node 32 Capacity Outdoor Wall Living room Concrete SOUTH
C[33] = air["rho"] * air["c"] * living_kitchen_volume                                                                      # Node 34 Capacity Air Living room/kitchen
C[35] = concrete["rho"] * concrete["c"] * hallway_east_wall_area * inner_concrete_wall_thickness                           # Node 36 Capacity Indoor Wall hallway Concrete EAST
C[37] = air["rho"] * air["c"] * hallway_volume                                                                             # Node 38 Capacity Air hallway
C[39] = concrete["rho"] * concrete["c"] * hallway_west_wall_area * inner_concrete_wall_thickness                           # Node 40 Capacity Outdoor Wall hallway Concrete EAST
C[43] = concrete["rho"] * concrete["c"] * bathroom_south_wall_area * inner_concrete_wall_thickness                         # Node 44 Capacity Indoor Wall bathroom Concrete South
C[45] = air["rho"] * air["c"] * bathroom_volume                                                                            # Node 46 Capacity Air bathroom
C[48] = insulation["rho"] * insulation["c"] * bathroom_north_wall_area * wall_insulation_thickness                         # Node 49 Capacity Outdoor Wall bathroom Insulation NORTH
C[49] = concrete["rho"] * concrete["c"] * bathroom_north_wall_area * outer_concrete_wall_thickness                         # Node 50 Capacity Outdoor Wall bathroom Concrete NORTH
C[52] = insulation["rho"] * insulation["c"] * bathroom_west_wall_area * wall_insulation_thickness                          # Node 53 Capacity Outdoor Wall bathroom Insulation WEST
C[53] = concrete["rho"] * concrete["c"] * bathroom_west_wall_area * outer_concrete_wall_thickness                          # Node 54 Capacity Outdoor Wall bathroom Concrete WEST
C[57] = concrete["rho"] * concrete["c"] * room1_east_wall_area * inner_concrete_wall_thickness                             # Node 58 Capacity Indoor Wall Room 1 Concrete EAST
C[59] = concrete["rho"] * concrete["c"] * room1_south_wall_area * inner_concrete_wall_thickness                            # Node 60 Capacity Indoor Wall Room 1 Concrete SOUTH
C[62] = concrete["rho"] * concrete["c"] * room1_west_wall_area * inner_concrete_wall_thickness                             # Node 63 Capacity Indoor Wall Room 1 Concrete WEST
C[64] = air["rho"] * air["c"] * room1_volume                                                                               # Node 65 Capacity Air Room 1
C[68] = concrete["rho"] * concrete["c"] * room1_north_wall_area * outer_concrete_wall_thickness                            # Node 69 Capacity Outdoor Wall Room 1 Concrete NORTH
C[70] = insulation["rho"] * insulation["c"] * room2_west_wall_area * wall_insulation_thickness                             # Node 71 Capacity Outdoor Wall Room 2 WEST
C[71] = insulation["rho"] * insulation["c"] * room2_south_wall_area * wall_insulation_thickness                            # Node 72 Capacity Outdoor Wall Room 2 Insulation SOUTH
C[72] = insulation["rho"] * insulation["c"] * hallway_west_wall_area * wall_insulation_thickness                           # Node 73 Capacity Outdoor Wall hallway Insulation EAST
C[75] = insulation["rho"] * insulation["c"] * room1_north_wall_area * wall_insulation_thickness                            # Node 76 Capacity Outdoor Wall Room 1 Insulation NORTH
C[77] = concrete["rho"] * concrete["c"] * living_kitchen_north_wall_area * inner_concrete_wall_thickness                   # Node 78 Capacity Outdoor Wall Living room Concrete NORTH
C[78] = concrete["rho"] * concrete["c"] * living_kitchen_east_wall_area * inner_concrete_wall_thickness                    # Node 79 Capacity Outdoor Wall Living room Concrete EAST
C[81] = ventilated_cavity["rho"] * ventilated_cavity["c"] * room2_roof_area * ventilated_cavity_thickness                  # Node 82 Capacity ventilated_cavity roof Room 2
C[83] = roof_insulation["rho"] * roof_insulation["c"] * room2_roof_area * roof_insulation_thickness                        # Node 84 Capacity insulation roof Room 2
C[85] = rafters["rho"] * rafters["c"] * room2_roof_area * rafter_thickness                                                 # Node 86 Capacity rafters roof Room 2
C[87] = plasterboard["rho"] * plasterboard["c"] * room2_roof_area * plasterboard_thickness                                 # Node 88 Capacity plasterboard roof Room 2
C[91] = ventilated_cavity["rho"] * ventilated_cavity["c"] * hallway_roof_area * ventilated_cavity_thickness                # Node 92 Capacity ventilated_cavity roof hallway
C[93] = roof_insulation["rho"] * roof_insulation["c"] * hallway_roof_area * roof_insulation_thickness                      # Node 94 Capacity insulation roof hallway
C[95] = rafters["rho"] * rafters["c"] * hallway_roof_area * rafter_thickness                                               # Node 96 Capacity rafters roof hallway
C[97] = plasterboard["rho"] * plasterboard["c"] * hallway_roof_area * plasterboard_thickness                               # Node 98 Capacity plasterboard roof hallway
C[101] = ventilated_cavity["rho"] * ventilated_cavity["c"] * bathroom_roof_area * ventilated_cavity_thickness              # Node 102 Capacity ventilated_cavity roof bathroom
C[103] = roof_insulation["rho"] * roof_insulation["c"] * bathroom_roof_area * roof_insulation_thickness                    # Node 104 Capacity insulation roof bathroom
C[105] = rafters["rho"] * rafters["c"] * bathroom_roof_area * rafter_thickness                                             # Node 106 Capacity rafters roof bathroom
C[107] = plasterboard["rho"] * plasterboard["c"] * bathroom_roof_area * plasterboard_thickness                             # Node 108 Capacity plasterboard roof bathroom
C[111] = ventilated_cavity["rho"] * ventilated_cavity["c"] * living_kitchen_south_roof_area * ventilated_cavity_thickness  # Node 112 Capacity ventilated_cavity roof Living room SOUTH
C[113] = roof_insulation["rho"] * roof_insulation["c"] * living_kitchen_south_roof_area * roof_insulation_thickness        # Node 114 Capacity insulation roof Living room SOUTH
C[115] = rafters["rho"] * rafters["c"] * living_kitchen_south_roof_area * rafter_thickness                                 # Node 116 Capacity rafters roof Living room SOUTH
C[117] = plasterboard["rho"] * plasterboard["c"] * living_kitchen_south_roof_area * plasterboard_thickness                 # Node 118 Capacity plasterboard roof Living room SOUTH
C[121] = ventilated_cavity["rho"] * ventilated_cavity["c"] * living_kitchen_north_roof_area * ventilated_cavity_thickness  # Node 122 Capacity ventilated_cavity roof Living room NORTH
C[123] = roof_insulation["rho"] * roof_insulation["c"] * living_kitchen_north_roof_area * roof_insulation_thickness        # Node 124 Capacity insulation roof Living room NORTH
C[125] = rafters["rho"] * rafters["c"] * living_kitchen_north_roof_area * rafter_thickness                                 # Node 126 Capacity rafters roof Living room NORTH
C[127] = plasterboard["rho"] * plasterboard["c"] * living_kitchen_north_roof_area * plasterboard_thickness                 # Node 128 Capacity plasterboard roof Living room NORTH
C[131] = ventilated_cavity["rho"] * ventilated_cavity["c"] * room1_roof_area * ventilated_cavity_thickness                 # Node 132 Capacity ventilated_cavity roof Room 1
C[133] = roof_insulation["rho"] * roof_insulation["c"] * room1_roof_area * roof_insulation_thickness                       # Node 134 Capacity insulation roof Room 1
C[135] = rafters["rho"] * rafters["c"] * room1_roof_area * rafter_thickness                                                # Node 136 Capacity rafters roof Room 1
C[137] = plasterboard["rho"] * plasterboard["c"] * room1_roof_area * plasterboard_thickness                                # Node 138 Capacity plasterboard roof Room 1
C[140] = glass["rho"] * glass["c"] * room2_window_area * glass_thickness                                                   # Node 141 Capacity glass window room 2 
C[142] = glass["rho"] * glass["c"] * bathroom_window_area * glass_thickness                                                # Node 143 Capacity glass window bathroom 
C[144] = glass["rho"] * glass["c"] * room1_window_area * glass_thickness                                                   # Node 145 Capacity glass window room 1
C[146] = glass["rho"] * glass["c"] * living_kitchen_window5_area * glass_thickness                                         # Node 147 Capacity glass window 5 living room kitchen
C[148] = glass["rho"] * glass["c"] * living_kitchen_window4_area * glass_thickness                                         # Node 149 Capacity glass window 4 living room kitchen
C[150] = glass["rho"] * glass["c"] * living_kitchen_window3_area * glass_thickness                                         # Node 151 Capacity glass window 3 living room kitchen
C[152] = glass["rho"] * glass["c"] * living_kitchen_window2_area * glass_thickness                                         # Node 153 Capacity glass window 2 living room kitchen
C[154] = glass["rho"] * glass["c"] * living_kitchen_window1_area * glass_thickness                                         # Node 155 Capacity glass window 1 living room kitchen

# Temperature source vector b
b = np.zeros(198, dtype=object)  #dtype object for the dyn model / values change over time

b[0] = 'outdoor_temperature'
b[5] = 'outdoor_temperature'
b[12] = 'outdoor_temperature'
b[13] = 'room2_setpoint'
b[23] = 'living_kitchen_setpoint1'
b[24] = 'living_kitchen_setpoint2'
b[25] = 'living_kitchen_setpoint3'
b[26] = 'outdoor_temperature'
b[33] = 'outdoor_temperature'
b[34] = 'outdoor_temperature'
b[41] = 'outdoor_temperature'
b[42] = 'outdoor_temperature'
b[47] = 'outdoor_temperature'
b[50] = 'outdoor_temperature'
b[51] = 'outdoor_temperature'
b[61] = 'outdoor_temperature'
b[71] = 'outdoor_temperature'
b[73] = 'outdoor_temperature'
b[74] = 'outdoor_temperature'
b[79] = 'outdoor_temperature'
b[84] = 'bathroom_setpoint'
b[98] = 'room1_setpoint'
b[99] = 'outdoor_temperature'
b[106] = 'outdoor_temperature'
b[116] = 'outdoor_temperature'
b[127] = 'outdoor_temperature'
b[138] = 'outdoor_temperature'
b[149] = 'outdoor_temperature'
b[160] = 'outdoor_temperature'
b[171] = 'outdoor_temperature'
b[182] = 'outdoor_temperature'
b[186] = 'outdoor_temperature'
b[188] = 'outdoor_temperature'
b[190] = 'outdoor_temperature'
b[192] = 'outdoor_temperature'
b[194] = 'outdoor_temperature'
b[196] = 'outdoor_temperature'

# Flow-rate source vector f

f = np.zeros(number_of_nodes, dtype=object)               # steady state no flow source

# Output vector y

y = np.zeros(number_of_nodes, dtype=float)              # Temperatures
y[9] = 1                                                # Output: Air Temperature  Room 2
y[33] = 1                                               # Output: Air Temperature Living room/kitchen
y[37] = 1                                               # Output: Air Temperature hallway
y[45] = 1                                               # Output: Air Temperature bathroom
y[64] = 1                                               # Output: Air Temperature Room 1


# Temperature vector in steady-state inactive in the dyn. model
#θ = np.linalg.inv(A.T @ conductance_matrix @ A) @ (A.T @ conductance_matrix @ b + f)   # define θ

# Flow-rate vector in steady-state inactive in the dyn. model
#q = conductance_matrix @ (-A @ θ + b)                                                  # define q

# Matrix column and row names                                      # Names for matrix columns and rows; otherwise the matrix output is not readable
number_of_temperature_nodes = 155                                  # number of temperature nodes
θ = [f'θ{i}' for i in range(number_of_temperature_nodes)]
number_of_flow_branches = 198                                      # number of flow branches
q = [f'q{i}' for i in range(number_of_flow_branches)]


# thermal circuit
A = pd.DataFrame(A, index=q, columns=θ)                     # eliminating nodes without a capacity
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
#print(us)                                              # print input vector us



#Eigenvalues
λ = np.linalg.eigvals(As)                               # compute eigenvalues of the system matrix As
stable_eigenvalues = λ[np.real(λ) < 0]                  # Extract stable eigenvalues (negative real part) for stability analysis


# time step
maximum_time_step = 2 * np.min(-1. / np.real(stable_eigenvalues))             # max time step for stability of Euler explicit (filtert zuerst nur die Eigenwerte mit negativem Realteil heraus)
dm4bem.print_rounded_time('maximum_time_step', maximum_time_step)             # print max time step for stability of Euler explicit
dt = dm4bem.round_time(maximum_time_step)                                     # round time step to a convenient value (abrunden))
dm4bem.print_rounded_time('dt', dt)                                           # print time step

#dt = 5.0    # time step in seconds                     # change time step  for testing purposes

# Settling time
settling_time = 4 * np.max(-1. / np.real(stable_eigenvalues))                 # compute settling time (4 times the largest time constant)
dm4bem.print_rounded_time('settling_time', settling_time)                     # print settling time

simulation_duration = np.ceil(settling_time / 3600) * 3600                    # simulation_duration: next multiple of 3600 s that is larger than settling_time
dm4bem.print_rounded_time('simulation_duration', simulation_duration)         # print simulation_duration

# time vector
n = int(np.floor(simulation_duration / dt))                                   # number of time steps
print(f"number of time steps = {n}")                                          # print number of time steps




# import weather data from Zürich Fluntern
from dm4bem import read_epw, sol_rad_tilt_surf          # import functions from dm4bem
filename = r"C:\Users\Marcel\OneDrive\Studium\Masterstudium ZHAW\VT_2_Kühlen mit Wärmepumpen im Wohnbau – Analyse des Einsatzes von Radiatoren\04 Modell\vsc\weather data\CHE_ZH_Zurich.Fluntern.066600_TMYx.2011-2025.epw"
[data, meta] = read_epw(filename, coerce_year=2020) # data -> over time; meta -> location; import all years
#print(meta)                                        # for exact location
data = data.sort_index()                            # sort data otherwise non-chronologicallity causing crash
start_date = '2020-07-25 18:00'                     # start date
end_date = '2020-08-01 17:00'                       # end date
weather_data = data.loc[start_date:end_date]        # filter data
del data                                            # delate non-relevant data
weather_data = weather_data[['temp_air', 'dir_n_rad', 'dif_h_rad']] # select importtant data Dry bulb air temperature, Direct normal radiation, Diffuse horizontal radiation 
#weather_data['temp_air'].plot()                     # create the plot Dry Bulb air temperature
#plt.xlabel("Time")
#plt.ylabel("Dry-bulb air temperature, θ / °C")
#plt.legend([])
#plt.show()

#weather_data[['dir_n_rad', 'dif_h_rad']].plot()    # create the plot  direct normal radiation, diffuse horizontal radiation
#plt.xlabel("Time")
#plt.ylabel("Solar radiation, Φ / (W·m⁻²)")
#plt.legend(['$Φ_{direct}$', '$Φ_{diffuse}$'])
#plt.show()

# Temperature sources
#outdoor_temperature =  weather_data['temp_air'] # Use the imported weather data  as outdoor temperatures

# Radiation values
albedo = 0.2                        # Reflexion of the ground [-]
alpha_wall = 0.6                    # alpha concrete wall [-]
alpha_roof = 0.7                    # alpha bricks roof [-]
tau_window = 0.7                    # portion of sunlight penetrating the window [-]




# setup temperature sources
input_data = pd.DataFrame(index=weather_data.index)                     # create an empty table for the temperatuere value
input_data ['outdoor_temperature'] = weather_data['temp_air']           # fill a column the table with outdoor temperatures from the data set
input_data['room2_setpoint'] = room2_setpoint                           # fill a column with the setpoint temperatures of room 2 
input_data['living_kitchen_setpoint1'] = living_kitchen_setpoint1       # fill a column with the setpoint temperatures of living room 1  
input_data['living_kitchen_setpoint2'] = living_kitchen_setpoint2       # fill a column with the setpoint temperatures of living room 2
input_data['living_kitchen_setpoint3'] = living_kitchen_setpoint3       # fill a column with the setpoint temperatures of living room 3
input_data['bathroom_setpoint'] = bathroom_setpoint                     # fill a column with the setpoint temperatures of bathroom
input_data['room1_setpoint'] = room1_setpoint                           # fill a column with the setpoint temperatures of room 1


# apply dm4bem.sol_rad_tilt_surf function
# slope: 90 = wall, 30 = roof;  azimuth: 0 = south, 90 = west, -90 = east, 180 = north
# the dm4bem function  can calculate the Irradiance [W/m2]
# submittig the values between () and sum axis 1 so he reads the data properly, the results are the irradiance for each surface
E_wall_south = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 90, 'azimuth': 0, 'latitude': meta['latitude']}, albedo).sum(axis=1)
E_wall_west = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 90, 'azimuth': 90, 'latitude': meta['latitude']}, albedo).sum(axis=1)
E_wall_east = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 90, 'azimuth': -90, 'latitude': meta['latitude']}, albedo).sum(axis=1)
E_wall_north = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 90, 'azimuth': 180, 'latitude': meta['latitude']}, albedo).sum(axis=1)
E_roof_south = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 30, 'azimuth': 0, 'latitude': meta['latitude']}, albedo).sum(axis=1)
E_roof_north = dm4bem.sol_rad_tilt_surf(weather_data, {'slope': 30, 'azimuth': 180, 'latitude': meta['latitude']}, albedo).sum(axis=1)

# redefine flow source vector f 
# Calculate solar radiation absorped by outdoor surfaces
# Φ = Alpha * Surface * Irrdaiance
input_data['Φ_room2_west_wall'] = alpha_wall * room2_west_wall_area * E_wall_west
f['θ0'] = 'Φ_room2_west_wall'
input_data['Φ_room2_south_wall'] = alpha_wall * room2_south_wall_area * E_wall_south
f['θ4'] = 'Φ_room2_south_wall'
input_data['Φ_living_kitchen_north_wall'] = alpha_wall * living_kitchen_north_wall_area * E_wall_north
f['θ16'] = 'Φ_living_kitchen_north_wall'
input_data['Φ_living_kitchen_east_wall'] = alpha_wall * living_kitchen_east_wall_area * E_wall_east
f['θ21'] = 'Φ_living_kitchen_east_wall'
input_data['Φ_living_kitchen_south_wall'] = alpha_wall * living_kitchen_south_wall_area * E_wall_south
f['θ32'] = 'Φ_living_kitchen_south_wall'
input_data['Φ_hallway_west_wall'] = alpha_wall * hallway_west_wall_area * E_wall_west
f['θ38'] = 'Φ_hallway_west_wall'
input_data['Φ_bathroom_north_wall'] = alpha_wall * bathroom_north_wall_area * E_wall_north
f['θ50'] = 'Φ_bathroom_north_wall'
input_data['Φ_bathroom_west_wall'] = alpha_wall * bathroom_west_wall_area * E_wall_west
f['θ54'] = 'Φ_bathroom_west_wall'
input_data['Φ_room1_north_wall'] = alpha_wall * room1_north_wall_area * E_wall_north
f['θ69'] = 'Φ_room1_north_wall'
input_data['Φ_room2_roof'] = alpha_roof * room2_roof_area * E_roof_south
f['θ79'] = 'Φ_room2_roof'
input_data['Φ_hallway_roof'] = alpha_roof * hallway_roof_area * E_roof_south
f['θ89'] = 'Φ_hallway_roof'
input_data['Φ_bathroom_roof'] = alpha_roof * bathroom_roof_area * E_roof_north
f['θ99'] = 'Φ_bathroom_roof'
input_data['Φ_living_kitchen_south_roof'] = alpha_roof * living_kitchen_south_roof_area * E_roof_south
f['θ109'] = 'Φ_living_kitchen_south_roof'
input_data['Φ_living_kitchen_north_roof'] = alpha_roof * living_kitchen_north_roof_area * E_roof_north
f['θ119'] = 'Φ_living_kitchen_north_roof'
input_data['Φ_room1_roof'] = alpha_roof * room1_roof_area * E_roof_north
f['θ129'] = 'Φ_room1_roof'


# Radiation through the window??
# Solar radiation on the window:  Φ = tau * Surface_Window * Irradiance * absortion coefficient indoor surfaces
# Node 33 has multiable windows
input_data['Φ_room2_window']           = tau_window * room2_window_area    * E_wall_south * alpha_wall
f['θ9']  = 'Φ_room2_window'
input_data['Φ_bathroom_window']        = tau_window * bathroom_window_area * E_wall_north * alpha_wall
f['θ45'] = 'Φ_bathroom_window'
input_data['Φ_room1_window']           = tau_window * room1_window_area    * E_wall_north * alpha_wall
f['θ64'] = 'Φ_room1_window'
input_data['Φ_living_kitchen_windows'] = tau_window * alpha_wall * (living_kitchen_window1_area * E_wall_north + (living_kitchen_window2_area + living_kitchen_window3_area) * E_wall_south+ (living_kitchen_window4_area + living_kitchen_window5_area) * E_wall_east)
f['θ33'] = 'Φ_living_kitchen_windows'


# New State space wit a new f vector
[As, Bs, Cs, Ds, us] = dm4bem.tc2ss(TC)

# adjust the dynmic weatherdata to our time steps
# input_data with timesteps according to dt, input_data.resample table with with time steps dt, value in between interpolate 
input_data = input_data.resample(f'{dt}s').interpolate(method='linear') 

u = dm4bem.inputs_in_time(us, input_data)       # new u_vektor (vector with the sources)
                                                # us contains the informations of the position while u the values over time

# time integration (explicit Euler)
I = np.eye(As.shape[0])                            # identity matrix
# Initial conditions
θ0 = 20.0                                # °C, initial temperatures
θ_ex = pd.DataFrame(index=u.index)      # create an empty table 
θ_ex[As.columns] = θ0                   # fill initial conditions in the table

for k in range(u.shape[0] - 1):
    θ_ex.iloc[k + 1] = (I + dt * As) @ θ_ex.iloc[k] + dt * Bs @ u.iloc[k] # use explicit euler (recognizeable with I PLUS dt)

# time variantion temperatur output 
y = (Cs @ θ_ex.T + Ds @ u.T).T

y.columns = ['Room 2', 'Living room/kitchen', 'Hallway', 'Bathroom', 'Room 1'] #print min, mean and mx room temperaturs
print(y.describe().loc[['min', 'mean', 'max']].round(1))

# plots 

t = dt * np.arange(y.shape[0])                          # time vector in s for temperatures: step number (0, 1, 2, ...) times dt
t_weather = 3600 * np.arange(weather_data.shape[0])     # time vector in s for hourly weather data: hour number times 3600 s

fig, axs = plt.subplots(2, 1, sharex=True, figsize=(12, 8))   # figure with 2 plots (2 rows, 1 column), shared time axis, size 12 x 8 inches

# plot outdoor and indoor temperatures
axs[0].plot(t / 3600 / 24, input_data['outdoor_temperature'],            # plot outdoor temperature; t/3600/24 converts seconds to days
            color='black', linestyle='--', label='$θ_{outdoor}$')        # black dashed line, name shown in the legend
for room in y.columns:                                                   # loop: repeat the next line for each room
    axs[0].plot(t / 3600 / 24, y[room], label=room)                      # plot the temperature curve of this room
axs[0].set(ylabel='Temperatures, $θ$ / °C',                              # label of the y-axis
           title='Simulation for weather')                               # title of the upper plot
axs[0].legend(loc='upper left', ncol=3)                                  # legend at the top left, in 3 columns

# plot solar radiation
axs[1].plot(t_weather / 3600 / 24, weather_data['dir_n_rad'], label='$E_{direct}$')   # plot direct radiation in the lower plot
axs[1].plot(t_weather / 3600 / 24, weather_data['dif_h_rad'], label='$E_{diffuse}$')  # plot diffuse radiation in the lower plot
axs[1].set(xlabel='Time, $t$ / day',                                     # label of the x-axis (time in days)
           ylabel='Solar radiation, $E$ / (W·m⁻²)')                      # label of the y-axis
axs[1].legend(loc='upper left')                                          # legend at the top left

fig.tight_layout()                                                       # adjust spacing so that nothing overlaps
plt.show()                                                               # display the figure