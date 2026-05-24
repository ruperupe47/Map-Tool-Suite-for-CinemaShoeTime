import Cinema_ShoeTime
import json
from typing import Final
import pprint


# グローバル変数
# ウインドウ宣言(定数):使用するときは、globalと書かなくて良い
WINDOW_WIGHT_MATH_COUNT : Final = 45
WINDOW_HEIGHT_MATH_COUNT : Final = 28
WINDOW_MATH_SIZE : Final = 25

## 背景_色
ba_r = 0
ba_g = 0
ba_b = 0

# 初期設定_背景_色
def Initial_setup_bac_color(data):
  ba_r = data["background_color"][0]
  ba_g = data["background_color"][1]
  ba_b = data["background_color"][2]
  return ba_r,ba_g,ba_b

# マップフレーム_枠色
map_frame_r = 0
map_frame_g = 0
map_frame_b = 0

# 初期設定_マップフレーム_枠色
def Initial_setup_frame_color(data):
  map_frame_r = data["map_frame_color"][0]
  map_frame_g = data["map_frame_color"][1]
  map_frame_b = data["map_frame_color"][2]
  return map_frame_r,map_frame_g,map_frame_b


map_tool_system = None
class Map_tool_system():
  def __init__(self):
    # マップ記録
    self.map_record = []
    self.move_map_x = 0
    self.move_map_y = 0
    self.map_last_x = 0
    self.map_last_y = 0
    
    self.click_mas_x = 0
    self.click_mas_y = 0
    
    # 選択ボックス
    self.box_bool_1 = True
    self.box_bool_2 = False
    self.box_bool_3 = False
    self.box_bool_4 = False
    self.box_bool_5 = False
    self.box_bool_6 = False
    self.box_bool_7 = False
    
    # マップタイプフラグ
    self.type = "A"
    
    # マップ移動フラグ
    self.move_map_key_flag = False
    
    # 編集可能クロック
    self.key_clock = 0
    
    # テスト
    self.Game_operation_flag = False
    self.Reset_player_coordinates_flag = "x"
    self.Reset_player_coordinates_x = "10"
    self.Reset_player_coordinates_y = "0"
    
    # 判定
    self.jugd_colr_flag = "z"
    self.jugd_colr_ser_r = "0"
    self.jugd_colr_ser_g = "0"
    self.jugd_colr_ser_b = "0"
    self.set_jugd_colr_ser_r = 255
    self.set_jugd_colr_ser_g = 255
    self.set_jugd_colr_ser_b = 255    
    self.judg_map = None
    self.kind_map = None

    # 種類
    self.map_tile_kind_dic = {}
    self.kind_tile_str = "1"
    self.tile_kind_flag = False
    
    # 画像
    self.map_img_dic_name = []    
    self.select_img = None
    
    # 図形
    self.recct_colr_flag = "z"
    self.rect_colr_ser_r = "0"
    self.rect_colr_ser_g = "0"
    self.rect_colr_ser_b = "0"
    self.set_rect_colr_ser_r = 255
    self.set_rect_colr_ser_g = 255
    self.set_rect_colr_ser_b = 255
    
    # 出力
    self.output_flag = "z"
    self.seed_maap_x = "0"
    self.seed_maap_y = "0"
  
    

# テスト(動作)
def test_stage(app,map_tool_system):
  # app.set_color(0,0,0)
  # app.rect(38,1)
  # プレイヤーの座標
  if app.click_mouse_grid_pos[1] in [2,3]:
    if app.click_mouse_grid_pos[0] in [38,39]:
      map_tool_system.Reset_player_coordinates_flag = "x"
    elif app.click_mouse_grid_pos[0] in [40,41]:
      map_tool_system.Reset_player_coordinates_flag = "y"
    else:
      map_tool_system.Reset_player_coordinates_flag = "z"
  else: 
    map_tool_system.Reset_player_coordinates_flag = "z"
  
  app.set_color(0)
  app.texts_free("プレイヤーの座標再設定","small_font",38*app.math_size,1*app.math_size-5)
  if  map_tool_system.Reset_player_coordinates_flag == "x":
    app.set_color(254,226,185)
    app.rect(38,2,2)
    app.set_color(255)
    app.rect(40,2,2)
  elif  map_tool_system.Reset_player_coordinates_flag == "y":
    app.set_color(255)
    app.rect(38,2,2)
    app.set_color(254,226,185)
    app.rect(40,2,2)
  elif  map_tool_system.Reset_player_coordinates_flag == "z":
    app.set_color(255)
    app.rect(38,2,2)
    app.rect(40,2,2)
  
  
  app.set_color(0)
  if map_tool_system.Reset_player_coordinates_flag == "x" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.Reset_player_coordinates_x = "0" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.Reset_player_coordinates_x = "1" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.Reset_player_coordinates_x = "2" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.Reset_player_coordinates_x = "3" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.Reset_player_coordinates_x = "4" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.Reset_player_coordinates_x = "5" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.Reset_player_coordinates_x = "6" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.Reset_player_coordinates_x = "7" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.Reset_player_coordinates_x = "8" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.Reset_player_coordinates_x = "9" + map_tool_system.Reset_player_coordinates_x
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.Reset_player_coordinates_x) > 0:
        map_tool_system.Reset_player_coordinates_x = map_tool_system.Reset_player_coordinates_x[1:]
      map_tool_system.key_clock = 0       
      
  if map_tool_system.Reset_player_coordinates_flag == "y" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.Reset_player_coordinates_y = "0" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.Reset_player_coordinates_y = "1" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.Reset_player_coordinates_y = "2" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.Reset_player_coordinates_y = "3" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.Reset_player_coordinates_y = "4" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.Reset_player_coordinates_y = "5" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.Reset_player_coordinates_y = "6" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.Reset_player_coordinates_y = "7" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.Reset_player_coordinates_y = "8" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.Reset_player_coordinates_y = "9" + map_tool_system.Reset_player_coordinates_y
      map_tool_system.key_clock = 0        
    if app.before_Backspace == 1:
      if len(map_tool_system.Reset_player_coordinates_y) > 0:
        map_tool_system.Reset_player_coordinates_y = map_tool_system.Reset_player_coordinates_y[1:]
      map_tool_system.key_clock = 0           
      
                  
  app.texts_free(map_tool_system.Reset_player_coordinates_x,"default_font",38*app.math_size,3*app.math_size-5)
  app.texts_free(map_tool_system.Reset_player_coordinates_y,"default_font",40*app.math_size,3*app.math_size-5)
  
  # 反映ボタン
  app.set_color(0)
  app.texts_free("反映ボタン","default_font",38*app.math_size,5*app.math_size-5)
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [6,7] and app.click_mouse_grid_pos[0] in [39,40]:
    app.set_color(254,226,185)
    if map_tool_system.Reset_player_coordinates_y == "":
      map_tool_system.Reset_player_coordinates_y = "0"
    if len(map_tool_system.map_record) <= int(map_tool_system.Reset_player_coordinates_y):
      map_tool_system.Reset_player_coordinates_y = str(len(map_tool_system.map_record))
    if int(map_tool_system.Reset_player_coordinates_y) <=  0:
      map_tool_system.Reset_player_coordinates_y = "0"
    if map_tool_system.Reset_player_coordinates_x == "":
      map_tool_system.Reset_player_coordinates_x = "0"
    if len(map_tool_system.map_record[0]) <= int(map_tool_system.Reset_player_coordinates_x):
      map_tool_system.Reset_player_coordinates_x = str(len(map_tool_system.map_record[0]))
    if int(map_tool_system.Reset_player_coordinates_x) <=  0:
      map_tool_system.Reset_player_coordinates_x = "0"
    map_tool_system.Reset_player_coordinates_y = str(int(map_tool_system.Reset_player_coordinates_y))
    map_tool_system.Reset_player_coordinates_x = str(int(map_tool_system.Reset_player_coordinates_x))
  else:
    app.set_color(255)
  app.rect(39,6,2)
  
  
  # スタートと停止
  if app.click_mouse_grid_pos[1] in [10,11]:
    if app.click_mouse_grid_pos[0] in [38,39]:
      map_tool_system.Game_operation_flag = True
    elif app.click_mouse_grid_pos[0] in [41,42]:
      map_tool_system.Game_operation_flag = False

  if map_tool_system.Game_operation_flag == True:
    app.set_color(254,226,185)
    app.rect(38,10,2)
    app.set_color(255)
    app.rect(41,10,2)
  elif map_tool_system.Game_operation_flag == False:
    app.set_color(255)
    app.rect(38,10,2)
    app.set_color(254,226,185)
    app.rect(41,10,2)

  app.set_color(0)
  app.texts_free("スタート","default_font",37*app.math_size+10,9*app.math_size-5)
  app.texts_free("停止","default_font",41*app.math_size+5,9*app.math_size-5)
  

  # プレイヤータイル
  # app.rect(39,10,2)
  

# 当たり判定
def jugd_stage(app,map_tool_system):
  app.set_color(0,0,0)
  app.texts_free("0:通行可","default_font",38*app.math_size,1*app.math_size)
  app.texts_free("1:通行不可","default_font",38*app.math_size,2*app.math_size)
  
  if app.click_mouse_grid_pos[1] in [5,6]:
    if app.click_mouse_grid_pos[0] in [38,39]:
      map_tool_system.jugd_colr_flag = "r"
    elif app.click_mouse_grid_pos[0] in [40,41]:
      map_tool_system.jugd_colr_flag = "g"
    elif app.click_mouse_grid_pos[0] in [42,43]:
      map_tool_system.jugd_colr_flag = "b"
    else:
      map_tool_system.jugd_colr_flag = "z"
  else: 
    map_tool_system.jugd_colr_flag = "z"
  
  # 画面色反映
  app.texts_free("文字色設定:RGB","default_font",38*app.math_size,4*app.math_size)
  if map_tool_system.jugd_colr_flag == "r":
    app.set_color(254,226,185)
    app.rect(38,5,2)
    app.set_color(255)
    app.rect(40,5,2)
    app.rect(42,5,2)
  elif map_tool_system.jugd_colr_flag == "g":
    app.set_color(255)
    app.rect(38,5,2)
    app.set_color(254,226,185)
    app.rect(40,5,2)
    app.set_color(255)
    app.rect(42,5,2)
  elif map_tool_system.jugd_colr_flag == "b":
    app.set_color(255)
    app.rect(38,5,2)
    app.rect(40,5,2)
    app.set_color(254,226,185)
    app.rect(42,5,2)
  elif map_tool_system.jugd_colr_flag == "z":
    app.set_color(255)
    app.rect(38,5,2)
    app.rect(40,5,2)
    app.rect(42,5,2)
  app.set_color(0)
  app.texts_free(map_tool_system.jugd_colr_ser_r,"default_font",38*app.math_size,6*app.math_size-5)
  app.texts_free(map_tool_system.jugd_colr_ser_g,"default_font",40*app.math_size,6*app.math_size-5)
  app.texts_free(map_tool_system.jugd_colr_ser_b,"default_font",42*app.math_size,6*app.math_size-5)
  
  if map_tool_system.jugd_colr_flag == "r" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.jugd_colr_ser_r = "0" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.jugd_colr_ser_r = "1" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.jugd_colr_ser_r = "2" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.jugd_colr_ser_r = "3" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.jugd_colr_ser_r = "4" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.jugd_colr_ser_r = "5" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.jugd_colr_ser_r = "6" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.jugd_colr_ser_r = "7" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.jugd_colr_ser_r = "8" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.jugd_colr_ser_r = "9" + map_tool_system.jugd_colr_ser_r
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.jugd_colr_ser_r) > 0:
        map_tool_system.jugd_colr_ser_r = map_tool_system.jugd_colr_ser_r[1:]
      map_tool_system.key_clock = 0       
  
  if map_tool_system.jugd_colr_flag == "g" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.jugd_colr_ser_g = "0" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.jugd_colr_ser_g = "1" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.jugd_colr_ser_g = "2" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.jugd_colr_ser_g = "3" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.jugd_colr_ser_g = "4" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.jugd_colr_ser_g = "5" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.jugd_colr_ser_g = "6" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.jugd_colr_ser_g = "7" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.jugd_colr_ser_g = "8" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.jugd_colr_ser_g = "9" + map_tool_system.jugd_colr_ser_g
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.jugd_colr_ser_g) > 0:
        map_tool_system.jugd_colr_ser_g = map_tool_system.jugd_colr_ser_g[1:]
      map_tool_system.key_clock = 0     
      
  if map_tool_system.jugd_colr_flag == "b" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.jugd_colr_ser_b = "0" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.jugd_colr_ser_b = "1" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.jugd_colr_ser_b = "2" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.jugd_colr_ser_b = "3" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.jugd_colr_ser_b = "4" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.jugd_colr_ser_b = "5" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.jugd_colr_ser_b = "6" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.jugd_colr_ser_b = "7" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.jugd_colr_ser_b = "8" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.jugd_colr_ser_b = "9" + map_tool_system.jugd_colr_ser_b
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.jugd_colr_ser_b) > 0:
        map_tool_system.jugd_colr_ser_b = map_tool_system.jugd_colr_ser_b[1:]
      map_tool_system.key_clock = 0   
  
  # 反映ボタン
  app.set_color(0)
  app.texts_free("反映ボタン","default_font",38*app.math_size,8*app.math_size-5)
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [9,10] and app.click_mouse_grid_pos[0] in [39,40]:
    app.set_color(254,226,185)
    if map_tool_system.jugd_colr_ser_r == "":
      map_tool_system.jugd_colr_ser_r = "0"
    if 255 <= int(map_tool_system.jugd_colr_ser_r):
      map_tool_system.jugd_colr_ser_r = "255"
    if int(map_tool_system.jugd_colr_ser_r) <=  0:
      map_tool_system.jugd_colr_ser_r = "0"
    map_tool_system.set_jugd_colr_ser_r = int(map_tool_system.jugd_colr_ser_r)

    if map_tool_system.jugd_colr_ser_g == "":
      map_tool_system.jugd_colr_ser_g = "0"
    if 255 <= int(map_tool_system.jugd_colr_ser_g):
      map_tool_system.jugd_colr_ser_g = "255"
    if int(map_tool_system.jugd_colr_ser_g) <=  0:
      map_tool_system.jugd_colr_ser_g = "0"
    map_tool_system.set_jugd_colr_ser_g = int(map_tool_system.jugd_colr_ser_g)
    
    if map_tool_system.jugd_colr_ser_b == "":
      map_tool_system.jugd_colr_ser_b = "0"
    if 255 <= int(map_tool_system.jugd_colr_ser_b):
      map_tool_system.jugd_colr_ser_b = "255"
    if int(map_tool_system.jugd_colr_ser_b) <=  0:
      map_tool_system.jugd_colr_ser_b = "0"
    map_tool_system.set_jugd_colr_ser_b = int(map_tool_system.jugd_colr_ser_b)    
  else:
    app.set_color(255)
  app.rect(39,9,2)

  app.set_color(0)
  app.texts_free("文字色","default_font",38*app.math_size,12*app.math_size-5)
  app.set_color(map_tool_system.set_jugd_colr_ser_r,map_tool_system.set_jugd_colr_ser_g,map_tool_system.set_jugd_colr_ser_b)
  app.rect(39,13,2)
      
  actual_x = map_tool_system.click_mas_x 
  actual_y = map_tool_system.click_mas_y 
  if 0 <= actual_y < len(map_tool_system.judg_map) and 0 <= actual_x < len(map_tool_system.judg_map[0]):
    if (6 <= app.click_mouse_grid_pos[0] and app.click_mouse_grid_pos[0] <= 35) and (2 <= app.click_mouse_grid_pos[1] and app.click_mouse_grid_pos[1] <= 21):
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[0] == 1:
        map_tool_system.judg_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 0
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[1] == 1:
        map_tool_system.judg_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 1
        map_tool_system.key_clock = 0   


  
    
    
    
# 種類(マップ種類)
def kind_stage(app,map_tool_system):
  # 例
  app.set_color(0,0,0)
  app.texts_free("選択肢一覧","default_font",38*app.math_size,5*app.math_size)
  app.text_box("0","default_font",39,7)
  app.text_box(":","default_font",40,7)
  app.texts_free("無","default_font",41*app.math_size,(7)*app.math_size)
  for  i in range(len(map_tool_system.map_tile_kind_dic)):
    app.text_box(str(i+1),"default_font",39,8+i)
    app.text_box(":","default_font",40,8+i)
    app.texts_free(map_tool_system.map_tile_kind_dic[i+1],"default_font",41*app.math_size,(8+i)*app.math_size)
  
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [7] and app.click_mouse_grid_pos[0] in [38]:
    app.set_color(254,226,185)
    map_tool_system.kind_tile_str = "0"
  else:
    app.set_color(255)
  app.rect(38,7)  
  for i in range(len(map_tool_system.map_tile_kind_dic)):
    if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [8+i] and app.click_mouse_grid_pos[0] in [38]:
      app.set_color(254,226,185)
      map_tool_system.kind_tile_str = str(i + 1)
    else:
      app.set_color(255)
    app.rect(38,8+i)
  # 選択中のもの
  app.set_color(0)
  app.texts_free("選択中のタイルナンバー","small_font",38*app.math_size,1*app.math_size)
  app.set_color(255)
  app.rect(39,2,2)
  app.set_color(0)
  app.texts_free(map_tool_system.kind_tile_str,"default_font",39*app.math_size,3*app.math_size)
  
  actual_x = map_tool_system.click_mas_x 
  actual_y = map_tool_system.click_mas_y
  if 0 <= actual_y < len(map_tool_system.kind_map) and 0 <= actual_x < len(map_tool_system.kind_map[0]):
    if (6 <= app.click_mouse_grid_pos[0] and app.click_mouse_grid_pos[0] <= 35) and (2 <= app.click_mouse_grid_pos[1] and app.click_mouse_grid_pos[1] <= 21):
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[0] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 0
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[1] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 1
        map_tool_system.key_clock = 0         
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[2] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 2
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[3] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 3
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[4] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 4
        map_tool_system.key_clock = 0          
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[5] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 5
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[6] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 6
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[7] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 7
        map_tool_system.key_clock = 0         
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[8] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 8
        map_tool_system.key_clock = 0   
      if  4 <= map_tool_system.key_clock and app.before_list_0to9[9] == 1:
        map_tool_system.kind_map[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = 9
        map_tool_system.key_clock = 0           
        
        
        
        
        
        
# 画像
def img_stage(app,map_tool_system):
  # 例
  app.set_color(0)
  app.texts_free("選択肢一覧","default_font",38*app.math_size,5*app.math_size)
  
  for i in range(len(map_tool_system.map_img_dic_name)):
    if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [7+i] and app.click_mouse_grid_pos[0] in [38]:
      app.set_color(254,226,185)
      map_tool_system.select_img = i
    else:
      app.set_color(255)
    app.rect(38,7+i)
    app.set_color(0)
    app.text_box(":","default_font",39,7+i)
    app.image_rect(map_tool_system.map_img_dic_name[i],40,7+i)
    
  # 選択中のもの
  app.texts_free("選択中のタイル","default_font",38*app.math_size,1*app.math_size)
  app.set_color(0)
  if map_tool_system.select_img == None:
    app.rect(39,2,2)
  else:
    # app.image_rect(map_tool_system.map_img_dic_name[map_tool_system.select_img] + "_big",39,2)
    if 0 <= map_tool_system.select_img < len(map_tool_system.map_img_dic_name):
      app.image_rect(
        map_tool_system.map_img_dic_name[map_tool_system.select_img] + "_big",
        39,
        2
      )
    
  actual_x = map_tool_system.click_mas_x 
  actual_y = map_tool_system.click_mas_y 
  if (6 <= app.click_mouse_grid_pos[0] and app.click_mouse_grid_pos[0] <= 35) and (2 <= app.click_mouse_grid_pos[1] and app.click_mouse_grid_pos[1] <= 21):
    if 0 <= actual_y < len(map_tool_system.map_record) and 0 <= actual_x < len(map_tool_system.map_record[0]):
      map_tool_system.map_record[actual_y][actual_x] = [2, [map_tool_system.map_img_dic_name[map_tool_system.select_img]]]


  
  
# 図形
def recct_stage(app,map_tool_system):
  app.set_color(0,0,0)
  app.texts_free("タイルの色","default_font",39*app.math_size,1*app.math_size)
  
  if app.click_mouse_grid_pos[1] in [6,7]:
    if app.click_mouse_grid_pos[0] in [38,39]:
      map_tool_system.recct_colr_flag = "r"
    elif app.click_mouse_grid_pos[0] in [40,41]:
      map_tool_system.recct_colr_flag = "g"
    elif app.click_mouse_grid_pos[0] in [42,43]:
      map_tool_system.recct_colr_flag = "b"
    else:
      map_tool_system.recct_colr_flag = "z"
  else: 
    map_tool_system.recct_colr_flag = "z"
  
  # 画面色反映
  app.texts_free("図形設定:RGB","default_font",38*app.math_size,5*app.math_size)
  if map_tool_system.recct_colr_flag == "r":
    app.set_color(254,226,185)
    app.rect(38,6,2)
    app.set_color(255)
    app.rect(40,6,2)
    app.rect(42,6,2)
  elif map_tool_system.recct_colr_flag == "g":
    app.set_color(255)
    app.rect(38,6,2)
    app.set_color(254,226,185)
    app.rect(40,6,2)
    app.set_color(255)
    app.rect(42,6,2)
  elif map_tool_system.recct_colr_flag == "b":
    app.set_color(255)
    app.rect(38,6,2)
    app.rect(40,6,2)
    app.set_color(254,226,185)
    app.rect(42,6,2)
  elif map_tool_system.recct_colr_flag == "z":
    app.set_color(255)
    app.rect(38,6,2)
    app.rect(40,6,2)
    app.rect(42,6,2)
    
  app.set_color(0)
  
  if map_tool_system.recct_colr_flag == "r" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.rect_colr_ser_r = "0" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.rect_colr_ser_r = "1" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.rect_colr_ser_r = "2" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.rect_colr_ser_r = "3" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.rect_colr_ser_r = "4" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.rect_colr_ser_r = "5" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.rect_colr_ser_r = "6" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.rect_colr_ser_r = "7" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.rect_colr_ser_r = "8" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.rect_colr_ser_r = "9" + map_tool_system.rect_colr_ser_r
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.rect_colr_ser_r) > 0:
        map_tool_system.rect_colr_ser_r = map_tool_system.rect_colr_ser_r[1:]
      map_tool_system.key_clock = 0      

  if map_tool_system.recct_colr_flag == "g" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.rect_colr_ser_g = "0" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.rect_colr_ser_g = "1" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.rect_colr_ser_g = "2" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.rect_colr_ser_g = "3" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.rect_colr_ser_g = "4" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.rect_colr_ser_g = "5" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.rect_colr_ser_g = "6" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.rect_colr_ser_g = "7" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.rect_colr_ser_g = "8" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.rect_colr_ser_g = "9" + map_tool_system.rect_colr_ser_g
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.rect_colr_ser_g) > 0:
        map_tool_system.rect_colr_ser_g = map_tool_system.rect_colr_ser_g[1:]
      map_tool_system.key_clock = 0      
      
  if map_tool_system.recct_colr_flag == "b" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.rect_colr_ser_b = "0" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.rect_colr_ser_b = "1" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.rect_colr_ser_b = "2" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.rect_colr_ser_b = "3" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.rect_colr_ser_b = "4" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.rect_colr_ser_b = "5" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.rect_colr_ser_b = "6" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.rect_colr_ser_b = "7" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.rect_colr_ser_b = "8" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.rect_colr_ser_b = "9" + map_tool_system.rect_colr_ser_b
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.rect_colr_ser_b) > 0:
        map_tool_system.rect_colr_ser_b = map_tool_system.rect_colr_ser_b[1:]
      map_tool_system.key_clock = 0      
  app.set_color(0)
  app.texts_free("反映ボタン","default_font",38*app.math_size,8*app.math_size-5)
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [9,10] and app.click_mouse_grid_pos[0] in [39,40]:
    app.set_color(254,226,185)
    if map_tool_system.rect_colr_ser_r == "":
      map_tool_system.rect_colr_ser_r = "0"
    if 255 <= int(map_tool_system.rect_colr_ser_r):
      map_tool_system.rect_colr_ser_r = "255"
    if int(map_tool_system.rect_colr_ser_r) <=  0:
      map_tool_system.rect_colr_ser_r = "0"
    map_tool_system.set_rect_colr_ser_r = int(map_tool_system.rect_colr_ser_r)
    
    if map_tool_system.rect_colr_ser_g == "":
      map_tool_system.rect_colr_ser_g = "0"
    if 255 <= int(map_tool_system.rect_colr_ser_g):
      map_tool_system.rect_colr_ser_g = "255"
    if int(map_tool_system.rect_colr_ser_g) <=  0:
      map_tool_system.rect_colr_ser_g = "0"
    map_tool_system.set_rect_colr_ser_g = int(map_tool_system.rect_colr_ser_g)  
    
    if map_tool_system.rect_colr_ser_b == "":
      map_tool_system.rect_colr_ser_b = "0"
    if 255 <= int(map_tool_system.rect_colr_ser_b):
      map_tool_system.rect_colr_ser_b = "255"
    if int(map_tool_system.rect_colr_ser_b) <=  0:
      map_tool_system.rect_colr_ser_b = "0"
    map_tool_system.set_rect_colr_ser_b = int(map_tool_system.rect_colr_ser_b)  
    
  app.texts_free(map_tool_system.rect_colr_ser_r,"default_font",38*app.math_size,7*app.math_size-5)
  app.texts_free(map_tool_system.rect_colr_ser_g,"default_font",40*app.math_size,7*app.math_size-5)
  app.texts_free(map_tool_system.rect_colr_ser_b,"default_font",42*app.math_size,7*app.math_size-5)
  
  app.set_color(255)
  app.rect(39,9,2)

  app.set_color(map_tool_system.set_rect_colr_ser_r,map_tool_system.set_rect_colr_ser_g,map_tool_system.set_rect_colr_ser_b)
  app.rect(40,2,2)
  
  actual_x = map_tool_system.click_mas_x + map_tool_system.move_map_x
  actual_y = map_tool_system.click_mas_y + map_tool_system.move_map_y
  actual_x = map_tool_system.click_mas_x 
  actual_y = map_tool_system.click_mas_y 
  if (6 <= app.click_mouse_grid_pos[0] and app.click_mouse_grid_pos[0] <= 35) and (2 <= app.click_mouse_grid_pos[1] and app.click_mouse_grid_pos[1] <= 21):
    if 0 <= actual_y < len(map_tool_system.map_record) and 0 <= actual_x < len(map_tool_system.map_record[0]):
      map_tool_system.map_record[map_tool_system.click_mas_y][map_tool_system.click_mas_x] = [1,[(map_tool_system.set_rect_colr_ser_r,map_tool_system.set_rect_colr_ser_g,map_tool_system.set_rect_colr_ser_b)]]
  
  
  
  
# 出力
def output_stage(app,map_tool_system):
  app.set_color(0)
  app.texts_free("マップ出力","default_font",39*app.math_size,1*app.math_size)
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [2,3] and app.click_mouse_grid_pos[0] in [40,41]:
    app.set_color(254,226,185)
    map_data = map_tool_system.map_record
    map_jud =  map_tool_system.judg_map
    map_kind = map_tool_system.kind_map
    file_name = "マップデータです.py"
    with open(file_name, "w", encoding="utf-8") as f:
      # 変数名を書く
      f.write("map_record = [\n")
      # 1行（yの1要素）ごとにループを回して書き込む
      for i, row in enumerate(map_data):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(map_data) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")
      
      
      f.write("\n")
      f.write("\n")
      
      # 変数名を書く
      f.write("map_jud = [\n")
      # 1行（yの1要素）ごとにループを回して書き込む
      for i, row in enumerate(map_jud):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(map_jud) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")

      f.write("\n")
      f.write("\n")
        
      # 変数名を書く
      f.write("map_kind = [\n")
      # 1行（yの1要素）ごとにループを回して書き込む
      for i, row in enumerate(map_kind):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(map_kind) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")    
  else:
    app.set_color(255)
  app.rect(40,2,2)
  
  app.set_color(0)
  app.texts_free("雛形作成(x,y)","default_font",39*app.math_size,5*app.math_size)
  app.texts_free("雛形出力","default_font",39*app.math_size,9*app.math_size)
  

  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [6,7] and app.click_mouse_grid_pos[0] in [39,40]:
    map_tool_system.output_flag = "x"
  elif app.click_now_bool == False and app.click_mouse_grid_pos[1] in [6,7] and app.click_mouse_grid_pos[0] in [41,42]:
    map_tool_system.output_flag = "y"
  elif app.click_now_bool == False:
    map_tool_system.output_flag = "z"
      
  if map_tool_system.output_flag == "x":
    app.set_color(254,226,185)
    app.rect(39,6,2)
    app.set_color(255)
    app.rect(41,6,2)
  elif map_tool_system.output_flag == "y":
    app.set_color(255)
    app.rect(39,6,2)
    app.set_color(254,226,185)
    app.rect(41,6,2)  
  elif map_tool_system.output_flag == "z":
    app.set_color(255)
    app.rect(39,6,2)
    app.rect(41,6,2)
    
  if map_tool_system.output_flag == "x" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.seed_maap_x = "0" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.seed_maap_x = "1" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.seed_maap_x= "2" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.seed_maap_x = "3" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.seed_maap_x = "4" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.seed_maap_x = "5" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.seed_maap_x = "6" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.seed_maap_x = "7" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.seed_maap_x = "8" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.seed_maap_x = "9" + map_tool_system.seed_maap_x
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.seed_maap_x) > 0:
        map_tool_system.seed_maap_x = map_tool_system.seed_maap_x[1:]
      map_tool_system.key_clock = 0      

  if map_tool_system.output_flag == "y" and  4 <= map_tool_system.key_clock:
    if app.before_list_0to9[0] == 1:
      map_tool_system.seed_maap_y = "0" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[1] == 1:
      map_tool_system.seed_maap_y = "1" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[2] == 1:
      map_tool_system.seed_maap_y= "2" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0     
    if app.before_list_0to9[3] == 1:
      map_tool_system.seed_maap_y = "3" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[4] == 1:
      map_tool_system.seed_maap_y = "4" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[5] == 1:
      map_tool_system.seed_maap_y = "5" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[6] == 1:
      map_tool_system.seed_maap_y = "6" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[7] == 1:
      map_tool_system.seed_maap_y = "7" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0
    if app.before_list_0to9[8] == 1:
      map_tool_system.seed_maap_y = "8" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0 
    if app.before_list_0to9[9] == 1:
      map_tool_system.seed_maap_y = "9" + map_tool_system.seed_maap_y
      map_tool_system.key_clock = 0       
    if app.before_Backspace == 1:
      if len(map_tool_system.seed_maap_y) > 0:
        map_tool_system.seed_maap_y = map_tool_system.seed_maap_y[1:]
      map_tool_system.key_clock = 0      
         

  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [10,11] and app.click_mouse_grid_pos[0] in [40,41]:
    app.set_color(254,226,185)
    if map_tool_system.seed_maap_x == "":
      map_tool_system.seed_maap_x = "0"
    if int(map_tool_system.seed_maap_x) <=  0:
      map_tool_system.seed_maap_x = "1"
    map_tool_system.seed_maap_x = str(int(map_tool_system.seed_maap_x))
    if map_tool_system.seed_maap_y == "":
      map_tool_system.seed_maap_y = "0"
    if int(map_tool_system.seed_maap_y) <=  0:
      map_tool_system.seed_maap_y = "1"
    map_tool_system.seed_maap_y = str(int(map_tool_system.seed_maap_y))
    seed_map_data =  [[[1, [(0, 0, 0)]] for _x in range(int(map_tool_system.seed_maap_x))] for _y in range(int(map_tool_system.seed_maap_y))]
    seed_map_jud_data =  [[ 1 for _x in range(int(map_tool_system.seed_maap_x))] for _y in range(int(map_tool_system.seed_maap_y))]
    seed_map_kind_data =  [[ 0 for _x in range(int(map_tool_system.seed_maap_x))] for _y in range(int(map_tool_system.seed_maap_y))]
    file_name = "マップデータです.py"
    with open(file_name, "w", encoding="utf-8") as f:
      # 変数名を書く
      f.write("seed_map_record = [\n")
      
      # 1行（yの1要素）ごとにループを回して書き込む
      for i, row in enumerate(seed_map_data):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(seed_map_data) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")    
      
      f.write("\n")
      f.write("\n")
      
      f.write("seed_map_jud_record = [\n")
      for i, row in enumerate(seed_map_jud_data):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(seed_map_jud_data) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")    
      
      f.write("\n")
      f.write("\n")
      
      f.write("seed_map_kind_record = [\n")
      for i, row in enumerate(seed_map_kind_data):
        row_str = pprint.pformat(row, width=1000, compact=True)
        f.write(f"  {row_str}")
        if i < len(seed_map_jud_data) - 1:
          f.write(",\n")
        else:
          f.write("\n")
      f.write("]")    
  else:
    app.set_color(255)
  app.rect(40,10,2)
  
  app.set_color(0)
  app.texts_free(map_tool_system.seed_maap_x,"default_font",39*app.math_size,7*app.math_size-5)
  app.texts_free(map_tool_system.seed_maap_y,"default_font",41*app.math_size,7*app.math_size-5)
  





  
def setting(app):
  app.set_tps(0.05)
  # app.set_fps(100)
  app.set_fps(1)
  
  global map_tool_system
  map_tool_system = Map_tool_system()
  # 設定.jsonから初期設定のためのデータを取得する
  with open('設定.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
  
  # 色
  global ba_r,ba_g,ba_b
  ba_r,ba_g,ba_b = Initial_setup_bac_color(data)
  
  # マップフレーム_枠色
  global map_frame_r,map_frame_g,map_frame_b
  map_frame_r,map_frame_g,map_frame_b = Initial_setup_frame_color(data)
  
  # フォント設定
  app.Font_settings() # default_font
  app.Font_settings("Big_font","フォント/NotoSerifJP-VariableFont_wght.ttf",40) # Big_font
  app.Font_settings("small_font","フォント/NotoSerifJP-VariableFont_wght.ttf",15) # small_font
  
  import マップ情報
  # マップ記録
  if not hasattr(マップ情報, "map_record"):
     map_record = [
       [[0,[]],[1,[(200,0,0)]]], #(0,0),(0,1)
       [[2,["テスト"]],[2,["テスト4"]]],
       [[1,[(200,0,0)]],[1,[(200,0,0)]]]
     ]
  else:
    map_record = マップ情報.map_record
  
  map_tool_system.map_record = map_record
  # map_record = [
  #   [[0,[]],[1,[(200,0,0)]]], #(0,0),(0,1)
  #   [[2,["テスト"]],[2,["テスト4"]]],
  #   [[1,[(200,0,0)]],[1,[(200,0,0)]]]
  # ]
  
  if not hasattr(マップ情報, "judg_map"):
     judg_map = [
       [0],[0], #(0,0),(0,1)
       [0],[0],
       [0],[0]
     ]
  else:
    judg_map = マップ情報.judg_map
  map_tool_system.judg_map = judg_map

  if not hasattr(マップ情報, "kind_map"):
     kind_map = [
       [0],[0], #(0,0),(0,1)
       [0],[0],
       [0],[0]
     ]
  else:
    kind_map = マップ情報.kind_map
  map_tool_system.kind_map = kind_map
    
  # マップタイルの種類の保存
  if not hasattr(マップ情報, "map_tile_kind_dic"):
     map_tile_kind_dic = {
       1: "草原"
     }
  else:
    map_tile_kind_dic = マップ情報.map_tile_kind_dic
  
  map_tool_system.map_tile_kind_dic = map_tile_kind_dic
  # print(map_tool_system.map_tile_kind_dic)
  
  # 画像宣言
  if not hasattr(マップ情報, "map_img_dic"):
    map_img_dic = {
    }
  else:
    map_img_dic = マップ情報.map_img_dic
    
  for k,v in map_img_dic.items():
    app.image_create(k,v)
    app.image_create(k+"_big",v,2)
    map_tool_system.map_img_dic_name.append(k)
      
  map_tool_system.select_img = 0
  
  # 切り抜き画像宣言
  if hasattr(マップ情報, "map_cut_img_dic"):
    for k,v in マップ情報.map_cut_img_dic.items():
      app.image_cut_create(k,v[0],v[1],v[2],v[3],1)
      app.image_cut_create(k+"_big",v[0],v[1],v[2],v[3],2)
      map_tool_system.map_img_dic_name.append(k)
      
  # 表示する最後の行を確定する
  if len(map_record[0]) <= 30:
    map_tool_system.map_last_x = len(map_record[0])
  else:
    map_tool_system.map_last_x = 30
    
  if len(map_record) <= 20:
    map_tool_system.map_last_y = len(map_record)
  else:
    map_tool_system.map_last_y = 20
      
    
    
  
  


def selct_box(app,text,con_y,box_bool):
  if box_bool == True:
    app.set_color(255,183,42)
  else:
    app.set_color(255)
  app.rect_free(1*app.math_size,con_y*app.math_size,3*app.math_size,2*app.math_size)
  app.set_color(0)
  # for i in range(len(text)):
  #   app.text_box_free(text[i],"default_font",1 * app.math_size + i*app.math_size ,con_y * app.math_size + WINDOW_MATH_SIZE/2)  
  app.texts_free(text,"default_font",1 * app.math_size,con_y * app.math_size + WINDOW_MATH_SIZE/2)
    

def ad_lib(app):
  global map_tool_system
  map_tool_system.key_clock += 1
  # 背景
  global ba_r,ba_g,ba_b
  app.set_color(ba_r,ba_g,ba_b)
  app.background()
  
  
  # ボックス変更
  if app.click_mouse_grid_pos[0] in [1, 2, 3]:
    # print("ok")
    if app.click_mouse_grid_pos[1] in [1, 2]:
      print("ok1")
      map_tool_system.box_bool_1 = True
      map_tool_system.box_bool_2 = False
      map_tool_system.box_bool_3 = False
      map_tool_system.box_bool_4 = False
      map_tool_system.box_bool_5 = False
      map_tool_system.box_bool_6 = False
      map_tool_system.box_bool_7 = False
    elif app.click_mouse_grid_pos[1] in [4, 5]:
      print("ok2")
      map_tool_system.box_bool_1 = False
      map_tool_system.box_bool_2 = True
      map_tool_system.box_bool_3 = False
      map_tool_system.box_bool_4 = False
      map_tool_system.box_bool_5 = False
      map_tool_system.box_bool_6 = False
      map_tool_system.box_bool_7 = False
    elif app.click_mouse_grid_pos[1] in [7, 8]:
      print("ok3")
      map_tool_system.box_bool_1 = False
      map_tool_system.box_bool_2 = False
      map_tool_system.box_bool_3 = True
      map_tool_system.box_bool_4 = False
      map_tool_system.box_bool_5 = False
      map_tool_system.box_bool_6 = False
      map_tool_system.box_bool_7 = False   
    elif app.click_mouse_grid_pos[1] in [10, 11]:
      print("ok4")
      map_tool_system.box_bool_1 = False
      map_tool_system.box_bool_2 = False
      map_tool_system.box_bool_3 = False
      map_tool_system.box_bool_4 = True
      map_tool_system.box_bool_5 = False
      map_tool_system.box_bool_6 = False
      map_tool_system.box_bool_7 = False
    elif app.click_mouse_grid_pos[1] in [13, 14]:
      print("ok5")
      map_tool_system.box_bool_1 = False
      map_tool_system.box_bool_2 = False
      map_tool_system.box_bool_3 = False
      map_tool_system.box_bool_4 = False
      map_tool_system.box_bool_5 = True
      map_tool_system.box_bool_6 = False
      map_tool_system.box_bool_7 = False
    elif app.click_mouse_grid_pos[1] in [16, 17]:
      # print("ok6")
      map_tool_system.box_bool_1 = False
      map_tool_system.box_bool_2 = False
      map_tool_system.box_bool_3 = False
      map_tool_system.box_bool_4 = False
      map_tool_system.box_bool_5 = False
      map_tool_system.box_bool_6 = True
      map_tool_system.box_bool_7 = False    
    # elif app.click_mouse_grid_pos[1] in [19, 20]:
    #   print("ok6")
    #   map_tool_system.box_bool_1 = False
    #   map_tool_system.box_bool_2 = False
    #   map_tool_system.box_bool_3 = False
    #   map_tool_system.box_bool_4 = False
    #   map_tool_system.box_bool_5 = False
    #   map_tool_system.box_bool_6 = False
    #   map_tool_system.box_bool_7 = True  
               
  # ボックス1
  con_y = 1
  box_bool = map_tool_system.box_bool_1
  selct_box(app,"テスト",con_y,box_bool)
  # ボックス2
  con_y = con_y + 3
  box_bool = map_tool_system.box_bool_2
  selct_box(app,"判定",con_y,box_bool)
  # ボックス2
  con_y = con_y + 3
  box_bool = map_tool_system.box_bool_3
  selct_box(app,"種類",con_y,box_bool)
  # ボックス3
  con_y = con_y + 3
  box_bool = map_tool_system.box_bool_4
  selct_box(app,"画像",con_y,box_bool)
  # ボックス4
  con_y = con_y + 3
  box_bool = map_tool_system.box_bool_5
  selct_box(app,"図形",con_y,box_bool) 
  # ボックス5
  con_y = con_y + 3
  box_bool = map_tool_system.box_bool_6
  selct_box(app,"出力",con_y,box_bool)
  # # ボックス6
  # con_y = con_y + 3
  # box_bool = map_tool_system.box_bool_7
  # selct_box(app,"設定",con_y,box_bool)
    
    
  # マップ描写
  app.set_color(0)
  app.rect_free(6*app.math_size,2*app.math_size,30*app.math_size,20*app.math_size)
  app.set_color(254,226,185)
  app.rect_free(5*app.math_size,1*app.math_size,1*app.math_size,22*app.math_size)
  app.rect_free(5*app.math_size,1*app.math_size,31*app.math_size,1*app.math_size)
  app.rect_free(36*app.math_size,1*app.math_size,1*app.math_size,22*app.math_size)
  app.rect_free(5*app.math_size,22*app.math_size,31*app.math_size,1*app.math_size)
  
  # マップタイプ選択(A,B)
  app.set_color(0)
  app.texts_free("マップタイプ選択","small_font",1*app.math_size,26*app.math_size)
  if app.click_mouse_grid_pos[1] in [24, 25]:
    if app.click_mouse_grid_pos[0] in [1, 2]:
      # print("ok_マップタイプ_A")
      map_tool_system.type = "A"
    elif app.click_mouse_grid_pos[0] in [3, 4]:
      map_tool_system.type = "B"
  if map_tool_system.type == "A":
    app.set_color(254,226,185)
    app.rect(1,24,2)
    app.set_color(255)
    app.rect(3,24,2)
  elif map_tool_system.type == "B":
    app.set_color(255)
    app.rect(1,24,2)
    app.set_color(254,226,185)
    app.rect(3,24,2)  
  app.set_color(0)
  app.text_box("A","Big_font",1,24)
  app.text_box("B","Big_font",3,24)
  
  
  # マップ移動座標(x,y)
  app.set_color(0)
  app.texts_free("マップ移動座標","small_font",7*app.math_size,26*app.math_size)
  app.set_color(254,226,185)
  app.rect(7,24,2)
  app.rect(9,24,2)
  app.set_color(0)
  # app.text_box("A","Big_font",1,24)
  # app.text_box("B","Big_font",3,24)
  app.texts_free(str(map_tool_system.move_map_x),"default_font",7*app.math_size,25*app.math_size)
  app.texts_free(str(map_tool_system.move_map_y),"default_font",9*app.math_size,25*app.math_size)
  
  # 現在のプレイヤー座標(x,y)
  app.set_color(0)
  app.texts_free("プレイヤー座標","small_font",13*app.math_size,26*app.math_size)
  app.set_color(254,226,185)
  app.rect(13,24,2)
  app.rect(15,24,2)
  app.set_color(0)
  # app.text_box("A","Big_font",1,24)
  # app.text_box("B","Big_font",3,24)
  
  
  # マップ操作フラグ(マップを固定するか操作するか)
  app.set_color(0)
  app.texts_free("マップ操作","small_font",19*app.math_size,26*app.math_size)
  app.texts_free("フラグ","small_font",19*app.math_size,27*app.math_size)
  if app.click_mouse_grid_pos[1] in [24,25]:
    if app.click_mouse_grid_pos[0] in [19,20]:
      map_tool_system.move_map_key_flag = True
    else:
      map_tool_system.move_map_key_flag = False
  else:
    map_tool_system.move_map_key_flag = False
    
  if map_tool_system.move_map_key_flag == True: 
    app.set_color(254,226,185)
  else:
    app.set_color(255)
  app.rect(19,24,2)
  
  if app.before_Arrow_keys[0] == 1 and 4 <= map_tool_system.key_clock and map_tool_system.move_map_key_flag == True:
    map_tool_system.move_map_x =  map_tool_system.move_map_x - 1
    map_tool_system.key_clock = 0
  if app.before_Arrow_keys[1] == 1 and 4 <= map_tool_system.key_clock and map_tool_system.move_map_key_flag == True:
    map_tool_system.move_map_x =  map_tool_system.move_map_x + 1
    map_tool_system.key_clock = 0    
    
  if app.before_Arrow_keys[2] == 1 and 4 <= map_tool_system.key_clock and map_tool_system.move_map_key_flag == True:
    map_tool_system.move_map_y =  map_tool_system.move_map_y - 1
    map_tool_system.key_clock = 0
  if app.before_Arrow_keys[3] == 1 and 4 <= map_tool_system.key_clock and map_tool_system.move_map_key_flag == True:
    map_tool_system.move_map_y =  map_tool_system.move_map_y + 1
    map_tool_system.key_clock = 0        
    
  # リセットフラグ(マップを0,0に戻す)
  app.set_color(0)
  app.texts_free("リセットフラグ","small_font",23*app.math_size,26*app.math_size)
  if app.click_now_bool == False and app.click_mouse_grid_pos[1] in [24, 25] and app.click_mouse_grid_pos[0] in [23, 24]:
    app.set_color(254,226,185)
    map_tool_system.move_map_x = 0
    map_tool_system.move_map_y = 0
  else:
    app.set_color(255)
  app.rect(23,24,2)  

  # 取得座標
  app.set_color(255)
  app.rect(28,24,2)  
  app.rect(30,24,2)  
  app.set_color(0)
  
  app.texts_free("取得座標","small_font",28*app.math_size,26*app.math_size) 
  mas_x = 0
  mas_y = 0
  if app.click_now_bool == False:
    x_ = app.click_mouse_grid_pos[0]
    y_ = app.click_mouse_grid_pos[1]
    if 6 <= x_ and x_ <= 35 and 2 <= y_ and y_ <= 21:
      mas_x = x_ - 6
      map_tool_system.click_mas_x = mas_x + map_tool_system.move_map_x
      mas_y = y_ - 2
      map_tool_system.click_mas_y = mas_y + map_tool_system.move_map_y
  app.texts_free(str(map_tool_system.click_mas_x),"default_font",28*app.math_size,25*app.math_size)
  app.texts_free(str(map_tool_system.click_mas_y),"default_font",30*app.math_size,25*app.math_size)
  
  
  if map_tool_system.box_bool_1 == True:
    # テスト
    test_stage(app,map_tool_system)
  elif map_tool_system.box_bool_2 == True:
    # 反映
    jugd_stage(app,map_tool_system)
  elif map_tool_system.box_bool_3 == True:
    # 種類
    kind_stage(app,map_tool_system)
  elif map_tool_system.box_bool_4 == True:
    # 画像
    img_stage(app,map_tool_system)
  elif map_tool_system.box_bool_5 == True:
    # 図形
    recct_stage(app,map_tool_system)
  elif map_tool_system.box_bool_6 == True:
    # 出力
    output_stage(app,map_tool_system)


  # マップ描写
  # if len(map_tool_system.map_recod[0]) 
  # fainal_x = map_tool_system.move_map_x
  # else:
  #   fainal_x = len(map_tool_system.map_recod[0])
  # if 
  # fainal_y = map_tool_system.move_map_y
  # app.limit_map_display(map_tool_system.map_record,6,2,0)
  
  # 制限をかける
  if map_tool_system.move_map_x <= 0:
    map_tool_system.move_map_x = 0 
  if len(map_tool_system.map_record[0]) <= map_tool_system.map_last_x + map_tool_system.move_map_x:
    map_tool_system.move_map_x = len(map_tool_system.map_record[0]) - map_tool_system.map_last_x

  if map_tool_system.move_map_y <= 0:
    map_tool_system.move_map_y = 0 
  if len(map_tool_system.map_record) <= map_tool_system.map_last_y + map_tool_system.move_map_y:
    map_tool_system.move_map_y = len(map_tool_system.map_record) - map_tool_system.map_last_y
      
  # 実描写 
  app.limit_map_display(map_tool_system.map_record,6,2,map_tool_system.move_map_x,map_tool_system.move_map_y,map_tool_system.map_last_x+map_tool_system.move_map_x,map_tool_system.map_last_y+map_tool_system.move_map_y)
  
  
  # グリッド線
  app.set_stroke_color(255)
  app.grid_lines(6,2,36,22)
  app.noFill()
  # クリックしたます
  if (6 <= app.click_mouse_grid_pos[0] and app.click_mouse_grid_pos[0] <= 35) and (2 <= app.click_mouse_grid_pos[1] and app.click_mouse_grid_pos[1] <= 21):
    app.set_stroke_color(120,255,120)
    app.rect(app.click_mouse_grid_pos[0],app.click_mouse_grid_pos[1])
  else:
    app.set_stroke_color(255)
    app.rect(app.click_mouse_grid_pos[0],app.click_mouse_grid_pos[1])
  app.set_stroke_color(0)
  # app.grid_lines(0,0,WINDOW_WIGHT_MATH_COUNT,WINDOW_HEIGHT_MATH_COUNT)
  app.key_output()
  # print(app.click_mouse_grid_pos[0],app.click_mouse_grid_pos[1])
    

  if len(map_tool_system.judg_map[0]) <= 30:
    len_x = len(map_tool_system.judg_map[0])
  else:
    len_x = 30
  if len(map_tool_system.judg_map) <= 20:
    len_y = len(map_tool_system.judg_map)
  else:
    len_y = 20  
  app.set_color(map_tool_system.set_jugd_colr_ser_r,map_tool_system.set_jugd_colr_ser_g,map_tool_system.set_jugd_colr_ser_b)
  for x in range(len_x):
    for y in range(len_y ):
      if map_tool_system.box_bool_2 == True:
        app.text_box(str(map_tool_system.judg_map[y+map_tool_system.move_map_y][x+map_tool_system.move_map_x]),"default_font",6+x,2+y)    

  if len(map_tool_system.kind_map[0]) <= 30:
    len_x = len(map_tool_system.kind_map[0])
  else:
    len_x = 30
  if len(map_tool_system.kind_map) <= 20:
    len_y = len(map_tool_system.kind_map)
  else:
    len_y = 20  
  app.set_color(map_tool_system.set_jugd_colr_ser_r,map_tool_system.set_jugd_colr_ser_g,map_tool_system.set_jugd_colr_ser_b)
  for x in range(len_x):
    for y in range(len_y ):
      if map_tool_system.box_bool_3 == True:
        app.text_box(str(map_tool_system.kind_map[y+map_tool_system.move_map_y][x+map_tool_system.move_map_x]),"default_font",6+x,2+y)    
        
        
if __name__ == '__main__':
  game =  Cinema_ShoeTime.Cinema_ShowTime(WINDOW_WIGHT_MATH_COUNT,WINDOW_HEIGHT_MATH_COUNT,WINDOW_MATH_SIZE,"マップ作成支援ツール")