import requests, win32com.client, os

# ── 1. API 호출 ───────────────────────────────────────
url    = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 37.5665, "longitude": 126.9780,
          "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
          "timezone": "Asia/Seoul", "wind_speed_unit": "kmh"}
res = requests.get(url, params=params)
c   = res.json()["current"]

# ── 2. 엑셀 실행 + 데이터 입력 ────────────────────────
excel = win32com.client.Dispatch("Excel.Application")
excel.Visible = True
wb = excel.Workbooks.Add()
ws = wb.Sheets(1)

rows = [("항목", "값"),
        ("기온(°C)",   c["temperature_2m"]),
        ("풍속(km/h)", c["wind_speed_10m"]),
        ("습도(%)",    c["relative_humidity_2m"])]

for i, (label, value) in enumerate(rows, start=1):
    ws.Cells(i, 1).Value = label
    ws.Cells(i, 2).Value = value

ws.Range("A1:B1").Font.Bold = True
ws.Columns("A:B").AutoFit()

# ── 3. 저장 ────────────────────────────────────────────
save_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "weather.xlsx")
wb.SaveAs(save_path, FileFormat=51)
excel.Quit()
print(f"완료: {save_path}")

