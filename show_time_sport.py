from collections import deque

# new_projection_frameに追加する仕組み
def Reservation(obj,name,parameter,list_parameter):
  new_projection_frame = deque()
    
  # for frame in obj.projection_frame:
  for i,frame in  enumerate(obj.projection_frame):
    # もし現在のコマが "sleep_time" だった場合
    if frame[0] == "sleep_time":
      # 背景更新用のコマンドを先に差し込む
      # 形式: [命令名, パラメータ, オブジェクト参照]
      new_projection_frame.append([name,parameter,list_parameter])
        
    # 本来のコマを追加
    new_projection_frame.append(frame)
    
  # 最後に中身を入れ替える
  obj.projection_frame = new_projection_frame
  # print(obj.projection_frame)





# 予約用のコマンド一覧
def background_Reservation(obj,parameter):
  Reservation(obj,"background_order",parameter,[obj])
  
  
def set_color_Reservation(obj,parameter):
  Reservation(obj,"set_color_order",parameter,[obj])
  
  
def rect_Reservation(obj,parameter):
  Reservation(obj,"rect_order",parameter,[obj])
  
  
def set_stroke_color_Reservation(obj,parameter):
  Reservation(obj,"set_stroke_color_order",parameter,[obj])
  
  
def noStroke_Reservation(obj,parameter):
  Reservation(obj,"noStroke_order",parameter,[obj])
  
  
def noFill_Reservation(obj,parameter):
  Reservation(obj,"noFill_order",parameter,[obj])
  
  
def set_fps_Reservation(obj,parameter):
  obj.stage_directions.append(["set_fps_order",parameter,[obj]])
  
def set_tps_Reservation(obj,parameter):
  obj.stage_directions.append(["set_tps_order",parameter,[obj]])

def rect_free_Reservation(obj,parameter):
  Reservation(obj,"rect_free_order",parameter,[obj])
  
def rect_animation_Reservation(obj,parameter):
  new_projection_frame = deque()
  
  wight_grid_coordinates_1 = parameter[0]
  height_grid_coordinates_1 = parameter[1]
  wight_grid_coordinates_2 = parameter[2]
  height_grid_coordinates_2 = parameter[3]
  Square_used = parameter[4]
  
  fps_count = 0 # 現在のfps量を測る
  amount_of_movement_wight = ((wight_grid_coordinates_2 - wight_grid_coordinates_1) * obj.math_size) / obj.fps # 1fps内での移動量(横)
  amount_of_movement_height = ((height_grid_coordinates_2 - height_grid_coordinates_1) * obj.math_size) / obj.fps # 1fps内での移動量(縦)
  
  
  for i,frame in  enumerate(obj.projection_frame):
    if frame[0] == "sleep_time":
      fps_count = fps_count + 1
      coordinate_wight = (wight_grid_coordinates_1 * obj.math_size) + (amount_of_movement_wight *  fps_count)
      # print(coordinate_wight)
      coordinate_height = (height_grid_coordinates_1 * obj.math_size) + (amount_of_movement_height *  fps_count)
      
      parameter_list = [coordinate_wight,coordinate_height,Square_used]
      # print(parameter_list)
      new_projection_frame.append(["rect_animation_order",parameter_list,[obj]])
        
    # 本来のコマを追加
    new_projection_frame.append(frame)
    
  # 最後に中身を入れ替える
  obj.projection_frame = new_projection_frame
  
  
def key_output_Reservation(obj,parameter):
  obj.stage_directions.append(["key_output_order",parameter,[obj]])
  

def Font_settings_Reservation(obj,parameter):
  obj.stage_directions.append(["Font_settings_order",parameter,[obj]]) 

def text_box_Reservation(obj,parameter):
  Reservation(obj,"text_box_order",parameter,[obj])
  
def text_box_free_Reservation(obj,parameter):
  Reservation(obj,"text_box_free_order",parameter,[obj])
  
  
def text_box_animation_Reservation(obj,parameter):
  new_projection_frame = deque()
  # print(parameter)
  output_text = parameter[0]
  font_obj_name = parameter[1]
  x_mas_con_1 = parameter[2]
  y_mas_con_1 = parameter[3]
  x_mas_con_2 = parameter[4]
  y_mas_con_2 = parameter[5]
    
  fps_count = 0 # 現在のfps量を測る
  amount_of_movement_wight = ((x_mas_con_2 - x_mas_con_1) * obj.math_size) / obj.fps # 1fps内での移動量(横)
  amount_of_movement_height = ((y_mas_con_2 - y_mas_con_1) * obj.math_size) / obj.fps # 1fps内での移動量(縦)
  
  
  for i,frame in  enumerate(obj.projection_frame):
    if frame[0] == "sleep_time":
      fps_count = fps_count + 1
      coordinate_wight = (x_mas_con_1 * obj.math_size) + (amount_of_movement_wight *  fps_count)
      # print(coordinate_wight)
      coordinate_height = (y_mas_con_1 * obj.math_size) + (amount_of_movement_height *  fps_count)
      # print(coordinate_wight)
      parameter_list = [output_text,font_obj_name,coordinate_wight,coordinate_height]
      new_projection_frame.append(["text_box_animation_order",parameter_list,[obj]])
    # 本来のコマを追加
    new_projection_frame.append(frame)
    
  # 最後に中身を入れ替える
  obj.projection_frame = new_projection_frame
  
  
  
def set_Border_size_Reservation(obj,parameter):
  Reservation(obj,"set_Border_size_order",parameter,[obj])
  
def image_create_Reservation(obj,parameter):
  obj.stage_directions.append(["image_create_order",parameter,[obj]]) 
  
def image_rect_Reservation(obj,parameter):
  Reservation(obj,"image_rect_order",parameter,[obj])
  
def image_cut_create_Reservation(obj,parameter):
  obj.stage_directions.append(["image_cut_create_order",parameter,[obj]]) 
  
  
def image_rect_animation_Reservation(obj,parameter):
  new_projection_frame = deque()
  # print(parameter)
  # image_name,x_mas_con_1,y_mas_con_1,x_mas_con_2,y_mas_con_2,math_size = 1
  image_name = parameter[0]
  x_mas_con_1 = parameter[1]
  y_mas_con_1 = parameter[2]
  x_mas_con_2 = parameter[3]
  y_mas_con_2 = parameter[4]
    
  fps_count = 0 # 現在のfps量を測る
  amount_of_movement_wight = ((x_mas_con_2 - x_mas_con_1) * obj.math_size) / obj.fps # 1fps内での移動量(横)
  amount_of_movement_height = ((y_mas_con_2 - y_mas_con_1) * obj.math_size) / obj.fps # 1fps内での移動量(縦)
  
  
  for i,frame in  enumerate(obj.projection_frame):
    if frame[0] == "sleep_time":
      fps_count = fps_count + 1
      coordinate_wight = (x_mas_con_1 * obj.math_size) + (amount_of_movement_wight *  fps_count)
      # print(coordinate_wight)
      coordinate_height = (y_mas_con_1 * obj.math_size) + (amount_of_movement_height *  fps_count)
      # print(coordinate_wight)
      parameter_list = [image_name,coordinate_wight,coordinate_height]
      new_projection_frame.append(["image_rect_animation_order",parameter_list,[obj]])
    # 本来のコマを追加
    new_projection_frame.append(frame)
    
  # 最後に中身を入れ替える
  obj.projection_frame = new_projection_frame


def line_display_Reservation(obj,parameter):
  Reservation(obj,"line_display_order",parameter,[obj])
  

def BGM_create_Reservation(obj,parameter):
  obj.stage_directions.append(["BGM_create_order",parameter,[obj]]) 
  
def BGM_play_Reservation(obj,parameter):
  obj.stage_directions.append(["BGM_play_order",parameter,[obj]]) 

# def BGM_loop_play_Reservation(obj,parameter):
#   obj.stage_directions.append(["BGM_loop_play_order",parameter,[obj]]) 
  
def BGM_volume_Reservation(obj,parameter):
  obj.stage_directions.append(["BGM_volume_order",parameter,[obj]]) 
  
def BGM_flag_reset_Reservation(obj,parameter):
  for i,frame in  enumerate(obj.projection_frame):
    if frame[0] == "sleep_time":
      # 形式: [命令名, パラメータ, オブジェクト参照]
      obj.projection_frame.insert(i-1,["BGM_flag_reset_order",parameter,[obj]])
      return 0

def BGM_stop_Reservation(obj,parameter):
  obj.stage_directions.append(["BGM_stop_order",parameter,[obj]]) 
  
def BGM_memory_delete_Reservation(obj,parameter):
  obj.stage_directions.append(["BGM_play_order",parameter,[obj]]) 
  obj.stage_directions.append(["BGM_memory_delete_order",parameter,[obj]]) 
  
  
def grid_lines_Reservation(obj,parameter):
  Reservation(obj,"grid_lines_order",parameter,[obj])
  
  
def map_display_Reservation(obj,parameter):
  Reservation(obj,"map_display_order",parameter,[obj])
  
  
def map_display_animation_Reservation(obj,parameter):
  new_projection_frame = deque()
  
  map = parameter[0]
  wight_grid_coordinates_1 = parameter[1]
  height_grid_coordinates_1 = parameter[2]
  wight_grid_coordinates_2 = parameter[3]
  height_grid_coordinates_2 = parameter[4]
  
  fps_count = 0 # 現在のfps量を測る
  amount_of_movement_wight = ((wight_grid_coordinates_2 - wight_grid_coordinates_1) * obj.math_size) / obj.fps # 1fps内での移動量(横)
  amount_of_movement_height = ((height_grid_coordinates_2 - height_grid_coordinates_1) * obj.math_size) / obj.fps # 1fps内での移動量(縦)
  
  
  for i,frame in  enumerate(obj.projection_frame):
    if frame[0] == "sleep_time":
      fps_count = fps_count + 1
      coordinate_wight = (wight_grid_coordinates_1 * obj.math_size) + (amount_of_movement_wight *  fps_count)
      coordinate_height = (height_grid_coordinates_1 * obj.math_size) + (amount_of_movement_height *  fps_count)
      
      parameter_list = [map,coordinate_wight,coordinate_height]
      new_projection_frame.append(["map_display_animation_order",parameter_list,[obj]])
        
    # 本来のコマを追加
    new_projection_frame.append(frame)
    
  # 最後に中身を入れ替える
  obj.projection_frame = new_projection_frame


def texts_free_Reservation(obj,parameter):
  Reservation(obj,"texts_free_order",parameter,[obj])
  
def limit_map_display_Reservation(obj,parameter):
  Reservation(obj,"limit_map_display_order",parameter,[obj])