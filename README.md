# RP2040 Weather Station (MicroPython + OLED)

#### Русский:
Автономная настольная метеостанция на базе микроконтроллера **WeAct RP2040**, датчика **BME280** и OLED-дисплея **0.96" (SSD1306)**. Прошивка написана на **MicroPython**, оснащена полностью русифицированным интерфейсом на 3 экрана, аналитикой микроклимата, суточным графиком температуры и переключением страниц штатной кнопкой `KEY`.

#### English:
Standalone desktop weather station powered by **WeAct RP2040**, **BME280**, and a **0.96" OLED display (SSD1306)**. Built with **MicroPython**, it features a custom Cyrillic UI across 3 pages, indoor comfort analytics, a 24-hour temperature chart, and manual page switching via the onboard `KEY` button.

> **Другая версия / Alternative version:** Реализация автономного CSV-логгера на чистом **C (Pico SDK + LittleFS)** находится в ветке [`legacy-c`](https://github.com/Eastway283/RP2040-meteo-station/tree/legacy-c).  
> A pure **C (Pico SDK + LittleFS)** CSV data logger implementation is available in the [`legacy-c`](https://github.com/Eastway283/RP2040-meteo-station/tree/legacy-c) branch.

---

## Возможности / Features

#### Русский:
- **Три экрана** с мгновенным переключением по встроенной кнопке **KEY (`GP23`)**:
  - **Экран 1 (Главный):** крупное отображение температуры (`°C`), относительной влажности (`%`) и атмосферного давления (`мм рт. ст.`).
  - **Экран 2 (Аналитика):** оценка микроклимата в помещении (`НОРМА`, `СУХО`, `ВЛАЖНО`, `ДУШНО`, `ЖАРКО`, `ХОЛОДНО`), расчёт точки росы по формуле Магнуса и краткосрочный барометрический прогноз погоды.
  - **Экран 3 (Суточный график):** автомасштабируемый график температуры за последние **24 часа** (`96` точек с шагом `15 минут` — по 1 точке на каждый пиксель ширины).
- **Две независимые шины I²C:** датчик (`I2C0`) и экран (`I2C1`) разведены на отдельные линии.
- **Кастомный шрифт:** встроенный попиксельный рендер кириллицы 8×8 и крупный шрифт без сторонних файлов шрифтов.
- **Полная автономность:** автоматический старт из `main.py` при подаче питания от любого USB-адаптера или пауэрбанка.

#### English:
- **Three display pages** switched manually via the onboard **KEY (`GP23`)** button:
  - **Page 1 (Main):** large temperature readout (`°C`), relative humidity (`%`), and barometric pressure (`mmHg`).
  - **Page 2 (Analytics):** room comfort status, Magnus dew point calculation, and short-term pressure trend forecast.
  - **Page 3 (24h Chart):** auto-scaled 24-hour temperature graph (`96` samples at `15-minute` intervals, 1 pixel per sample).
- **Dual hardware I²C buses:** sensor (`I2C0`) and OLED (`I2C1`) run on separate lines.
- **Custom font engine:** built-in 8×8 Cyrillic pixel glyphs and 2x large digits with zero external font files.
- **Standalone operation:** auto-boots from `main.py` on any USB power supply.

---

## Аппаратное обеспечение / Hardware

#### Русский:
- **Микроконтроллер:** WeAct RP2040 (8 МБ Flash) или совместимая плата на RP2040
- **Датчик:** BME280 (температура, влажность, давление)
- **Дисплей:** OLED 0.96" 128×64 I²C (контроллер SSD1306)

#### English:
- **MCU:** WeAct RP2040 (8 MB Flash) or compatible RP2040 board
- **Sensor:** BME280 (temperature, humidity, pressure)
- **Display:** 0.96" 128×64 I²C OLED (SSD1306)

### Схема подключения / Wiring
- **BME280 (`I2C0`):** `VCC -> 3V3`, `GND -> GND`, `SDA -> GP4`, `SCL -> GP5` *(если на модуле есть пин `CS` — подключить к `3V3`)*
- **OLED 0.96" SSD1306 (`I2C1`):** `VCC -> 3V3`, `GND -> GND`, `SDA -> GP6`, `SCL -> GP7`
- **Кнопка управления:** встроенная кнопка `KEY` (`USR`) на плате WeAct RP2040 (`GP23`)

---

## Установка и запуск / Installation

#### Русский:
1. Установите редактор **[Thonny](https://thonny.org)**.
2. Зажмите кнопку `BOOTSEL` на плате RP2040, подключите её к ПК по USB и установите **MicroPython** (*Настроить интерпретатор -> Установить или обновить MicroPython*).
3. Установите пакеты через меню *Инструменты -> Управление пакетами...*:
   - `micropython-bme280`
   - `micropython-ssd1306`
4. Скопируйте файл [`main.py`](main.py) в корень памяти микроконтроллера и перезагрузите плату.

#### English:
1. Install **[Thonny](https://thonny.org)**.
2. Hold `BOOTSEL` while plugging the RP2040 into USB and flash **MicroPython** (*Configure interpreter -> Install or update MicroPython*).
3. Install required packages via *Tools -> Manage packages...*:
   - `micropython-bme280`
   - `micropython-ssd1306`
4. Upload [`main.py`](main.py) to the root directory of the board and reboot.

---

## Авторы / Authors
Разработано **Eastway283 & KocTo4Ka18** в учебных целях. Лицензия — [MIT](LICENSE).
