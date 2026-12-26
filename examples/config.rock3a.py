LANGUAGE = "zh-cn"
# 根据实际接线修改对应板型的引脚。GPIO 编号使用 gpiochip 的 line offset。
#dc GPIO0_C1
#backlight GPIO4_D1
DISPLAY_CONFIG = {'port': 3, 'cs': 0, 'dc': (0, 17), 'rst': None, 'backlight': (4, 25), 'spi_speed_hz': 40 * 1000 * 1000}
