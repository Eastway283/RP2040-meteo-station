from machine import Pin, I2C
import time
import math
import framebuf
import bme280
import ssd1306

# Инициализация шин I2C
i2c_sensor = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
i2c_oled = I2C(1, sda=Pin(6), scl=Pin(7), freq=400000)

bme = bme280.BME280(i2c=i2c_sensor)
oled = ssd1306.SSD1306_I2C(128, 64, i2c_oled)

# Встроенная пользовательская кнопка KEY (USR) на плате WeAct RP2040 (GP23)
btn_key = Pin(23, Pin.IN, Pin.PULL_UP)

# Попиксельный шрифт 8x8 для русских букв
RUS_FONT = {
    'А': [0x18, 0x24, 0x42, 0x7E, 0x42, 0x42, 0x42, 0x00],
    'Б': [0x7E, 0x40, 0x7C, 0x42, 0x42, 0x42, 0x7C, 0x00],
    'В': [0x7C, 0x42, 0x42, 0x7C, 0x42, 0x42, 0x7C, 0x00],
    'Г': [0x7E, 0x40, 0x40, 0x40, 0x40, 0x40, 0x40, 0x00],
    'Д': [0x1E, 0x22, 0x22, 0x22, 0x22, 0x7F, 0x41, 0x00],
    'Е': [0x7E, 0x40, 0x40, 0x7C, 0x40, 0x40, 0x7E, 0x00],
    'Ж': [0x49, 0x49, 0x2A, 0x1C, 0x2A, 0x49, 0x49, 0x00],
    'З': [0x3C, 0x42, 0x02, 0x1C, 0x02, 0x42, 0x3C, 0x00],
    'И': [0x42, 0x46, 0x4A, 0x52, 0x62, 0x42, 0x42, 0x00],
    'Й': [0x18, 0x00, 0x42, 0x46, 0x5A, 0x62, 0x42, 0x00],
    'К': [0x42, 0x44, 0x48, 0x70, 0x48, 0x44, 0x42, 0x00],
    'Л': [0x1E, 0x22, 0x22, 0x22, 0x22, 0x22, 0x62, 0x00],
    'М': [0x42, 0x66, 0x5A, 0x42, 0x42, 0x42, 0x42, 0x00],
    'Н': [0x42, 0x42, 0x42, 0x7E, 0x42, 0x42, 0x42, 0x00],
    'О': [0x3C, 0x42, 0x42, 0x42, 0x42, 0x42, 0x3C, 0x00],
    'П': [0x7E, 0x42, 0x42, 0x42, 0x42, 0x42, 0x42, 0x00],
    'Р': [0x7C, 0x42, 0x42, 0x7C, 0x40, 0x40, 0x40, 0x00],
    'С': [0x3C, 0x42, 0x40, 0x40, 0x40, 0x42, 0x3C, 0x00],
    'Т': [0x7F, 0x08, 0x08, 0x08, 0x08, 0x08, 0x08, 0x00],
    'У': [0x42, 0x42, 0x42, 0x3E, 0x02, 0x42, 0x3C, 0x00],
    'Ф': [0x18, 0x7E, 0x5A, 0x5A, 0x7E, 0x18, 0x18, 0x00],
    'Х': [0x42, 0x42, 0x24, 0x18, 0x24, 0x42, 0x42, 0x00],
    'Ц': [0x42, 0x42, 0x42, 0x42, 0x42, 0x7F, 0x01, 0x00],
    'Ч': [0x42, 0x42, 0x42, 0x3E, 0x02, 0x02, 0x02, 0x00],
    'Ш': [0x49, 0x49, 0x49, 0x49, 0x49, 0x49, 0x7F, 0x00],
    'Щ': [0x49, 0x49, 0x49, 0x49, 0x49, 0x7F, 0x01, 0x00],
    'Ъ': [0x60, 0x20, 0x3C, 0x22, 0x22, 0x22, 0x3C, 0x00],
    'Ы': [0x42, 0x42, 0x72, 0x4A, 0x4A, 0x4A, 0x72, 0x00],
    'Ь': [0x40, 0x40, 0x7C, 0x42, 0x42, 0x42, 0x7C, 0x00],
    'Э': [0x3C, 0x42, 0x02, 0x1E, 0x02, 0x42, 0x3C, 0x00],
    'Ю': [0x4C, 0x52, 0x52, 0x72, 0x52, 0x52, 0x4C, 0x00],
    'Я': [0x3E, 0x42, 0x42, 0x3E, 0x0A, 0x12, 0x22, 0x00],
    '°': [0x18, 0x24, 0x24, 0x18, 0x00, 0x00, 0x00, 0x00],
}

def draw_text(text, x, y, scale=1):
    buf = bytearray(8)
    fb = framebuf.FrameBuffer(buf, 8, 8, framebuf.MONO_VLSB)
    cur_x = x
    for ch in text.upper():
        if ch in RUS_FONT:
            glyph = RUS_FONT[ch]
            for row in range(8):
                for col in range(8):
                    if (glyph[row] >> (7 - col)) & 1:
                        oled.fill_rect(cur_x + col * scale, y + row * scale, scale, scale, 1)
        else:
            fb.fill(0)
            fb.text(ch, 0, 0, 1)
            for col in range(8):
                for row in range(8):
                    if fb.pixel(col, row):
                        oled.fill_rect(cur_x + col * scale, y + row * scale, scale, scale, 1)
        cur_x += 8 * scale

def calc_dew_point(t, rh):
    a = 17.27
    b = 237.7
    alpha = ((a * t) / (b + t)) + math.log(max(rh, 1.0) / 100.0)
    return round((b * alpha) / (a - alpha), 1)

def get_comfort(t, rh):
    if t < 18:
        return "ХОЛОДНО"
    if t > 26 and rh > 60:
        return "ДУШНО"
    if t > 26:
        return "ЖАРКО"
    if rh < 30:
        return "СУХО"
    if rh > 65:
        return "ВЛАЖНО"
    return "НОРМА"

# История температуры за 24 часа: 96 точек (шаг 15 минут = 1 пиксель на точку)
TEMP_MAX_POINTS = 96
TEMP_INTERVAL_MS = 900000  # 15 минут (900 000 мс)
temp_history = []
last_temp_hist_time = time.ticks_ms()

# Короткий буфер давления только для прогноза погоды (6 точек с шагом 10 минут)
press_history = []
last_press_hist_time = time.ticks_ms()

def update_histories(current_t, current_p):
    global last_temp_hist_time, last_press_hist_time
    now = time.ticks_ms()
    
    if not temp_history or time.ticks_diff(now, last_temp_hist_time) >= TEMP_INTERVAL_MS:
        temp_history.append(current_t)
        if len(temp_history) > TEMP_MAX_POINTS:
            temp_history.pop(0)
        last_temp_hist_time = now
        
    if not press_history or time.ticks_diff(now, last_press_hist_time) >= 600000:
        press_history.append(current_p)
        if len(press_history) > 6:
            press_history.pop(0)
        last_press_hist_time = now

def get_forecast():
    if len(press_history) < 2:
        return "СБОР ДАННЫХ..."
    lookback = min(3, len(press_history) - 1)
    diff = press_history[-1] - press_history[-1 - lookback]
    if diff >= 0.5:
        return "К ЯСНОЙ ПОГОДЕ"
    elif diff <= -0.5:
        return "К ОСАДКАМ"
    else:
        return "БЕЗ ПЕРЕМЕН"

# Индикатор из 3 точек в правом верхнем углу
def draw_page_dots(page):
    for i in range(1, 4):
        x = 104 + (i - 1) * 7
        if i == page:
            oled.fill_rect(x, 2, 4, 4, 1)
        else:
            oled.rect(x, 2, 4, 4, 1)

def draw_main_screen(t_val, h_val, p_mmhg):
    oled.fill(0)
    draw_page_dots(1)
    
    temp_text = f"{t_val:.1f}°C"
    start_x = max(0, (100 - len(temp_text) * 16) // 2)
    draw_text(temp_text, start_x, 4, scale=2)
    
    oled.hline(0, 26, 128, 1)
    draw_text(f"ВЛАЖН: {h_val:.1f}%", 2, 34, scale=1)
    draw_text(f"ДАВЛ: {p_mmhg:.1f} ММ", 2, 50, scale=1)
    oled.show()

def draw_analytics_screen(comfort, dew_point, forecast):
    oled.fill(0)
    draw_page_dots(2)
    
    draw_text("АНАЛИТИКА", 2, 2, scale=1)
    oled.hline(0, 13, 128, 1)
    draw_text(f"КЛИМАТ: {comfort}", 2, 20, scale=1)
    draw_text(f"РОСА: {dew_point:.1f}°C", 2, 35, scale=1)
    draw_text(forecast, 2, 50, scale=1)
    oled.show()

def draw_temp_graph(current_t):
    oled.fill(0)
    draw_page_dots(3)
    
    draw_text(f"24Ч: {current_t:.1f}°C", 2, 2, scale=1)
    oled.hline(0, 12, 128, 1)
    
    # Ширина рабочей области 96 пикселей -> ровно 1 пиксель на 1 точку за 24 часа
    gx, gy, gw, gh = 29, 16, 96, 45
    oled.vline(gx, gy, gh, 1)
    oled.hline(gx, gy + gh, gw, 1)
    
    if len(temp_history) < 2:
        oled.text(f"{current_t:.1f}", 0, gy + 18)
        oled.fill_rect(gx + 2, gy + 21, 3, 3, 1)
        draw_text("ЖДУ ТОЧКИ...", gx + 8, gy + 18, scale=1)
        oled.show()
        return
    
    t_min = min(temp_history)
    t_max = max(temp_history)
    
    span = t_max - t_min
    if span < 1.0:
        mid = (t_max + t_min) / 2
        t_min = mid - 0.5
        t_max = mid + 0.5
        span = 1.0
    
    oled.text(f"{t_max:.1f}"[:4], 0, gy)
    oled.text(f"{t_min:.1f}"[:4], 0, gy + gh - 7)
    
    step_x = (gw - 2) / (TEMP_MAX_POINTS - 1)
    prev_x = None
    prev_y = None
    for i, val in enumerate(temp_history):
        px = int(gx + 1 + i * step_x)
        norm = (val - t_min) / span
        py = int(gy + gh - 2 - norm * (gh - 4))
        
        if prev_x is not None:
            oled.line(prev_x, prev_y, px, py, 1)
        prev_x, prev_y = px, py
    
    if prev_x is not None:
        oled.fill_rect(prev_x - 1, prev_y - 1, 3, 3, 1)
    oled.show()

# Переменные состояния
current_page = 1
last_btn_state = 1
last_debounce_time = 0
last_sensor_read = 0

t_val = 0.0
h_val = 0.0
p_mmhg = 0.0
need_redraw = True

# Основной цикл
while True:
    now = time.ticks_ms()
    
    # 1. Чтение датчика каждые 2 секунды
    if last_sensor_read == 0 or time.ticks_diff(now, last_sensor_read) >= 2000:
        t_str, p_str, h_str = bme.values
        t_val = round(float(t_str.replace('C', '')), 1)
        h_val = round(float(h_str.replace('%', '')), 1)
        p_mmhg = round(float(p_str.replace('hPa', '')) * 0.750062, 1)
        update_histories(t_val, p_mmhg)
        last_sensor_read = now
        need_redraw = True
    
    # 2. Обработка нажатия кнопки KEY (GP23 замыкается на GND -> 0)
    btn_state = btn_key.value()
    if btn_state == 0 and last_btn_state == 1:
        if time.ticks_diff(now, last_debounce_time) > 200:
            current_page = (current_page % 3) + 1
            last_debounce_time = now
            need_redraw = True
    last_btn_state = btn_state
    
    # 3. Перерисовка активного экрана
    if need_redraw:
        if current_page == 1:
            draw_main_screen(t_val, h_val, p_mmhg)
        elif current_page == 2:
            comfort = get_comfort(t_val, h_val)
            dew_point = calc_dew_point(t_val, h_val)
            forecast = get_forecast()
            draw_analytics_screen(comfort, dew_point, forecast)
        elif current_page == 3:
            draw_temp_graph(t_val)
        need_redraw = False
    
    time.sleep_ms(20)

