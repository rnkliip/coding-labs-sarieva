Python 3.13.12 (tags/v3.13.12:1cbe481, Feb  3 2026, 18:22:25) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> 
= RESTART: C:/Users/acer1/AppData/Local/Programs/Python/Python313/ustanovka.py =
Requirement already satisfied: cryptography in c:\users\acer1\appdata\local\programs\python\python313\lib\site-packages (51.0.1)
Requirement already satisfied: cffi>=2.0.0 in c:\users\acer1\appdata\local\programs\python\python313\lib\site-packages (from cryptography) (2.1.1)
Requirement already satisfied: pycparser in c:\users\acer1\appdata\local\programs\python\python313\lib\site-packages (from cffi>=2.0.0->cryptography) (3.12)


[notice] A new release of pip is available: 25.3 -> 26.3.1
[notice] To update, run: pythonw.exe -m pip install --upgrade pip

ГОТОВО
>>> 
= RESTART: C:/Users/acer1/AppData/Local/Programs/Python/Python313/ustanovka.py =
Строка AIS: 15Mg=@P0000000003
Исходное сообщение:
ID:366857538|LAT:0.04096|LON:0.00000|COURSE:180|SPEED:0.0|STATUS:UNDERWAY

--- Отправка ---
Размер исходный: 73 байт
Размер сжатый: 74 байт
Размер зашифрованный: 137 байт
CRC-32: A294F435

--- Сценарий 1: канал с помехой ---
CRC получен: A294F435, вычислен: C056ABBA
ОШИБКА: CRC не совпадает. Запрос повторной передачи.

--- Сценарий 2: повторная передача без ошибок ---
CRC получен: A294F435, вычислен: A294F435
CRC совпадает. Восстановленное сообщение:
ID:366857538|LAT:0.04096|LON:0.00000|COURSE:180|SPEED:0.0|STATUS:UNDERWAY

Исходное и восстановленное совпадают: да
