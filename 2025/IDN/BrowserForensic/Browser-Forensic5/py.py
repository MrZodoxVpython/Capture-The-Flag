import datetime

# Webkit timestamp dalam mikrodetik
webkit_timestamp = 13390724292042433

# Mengonversi ke detik
time_in_seconds = webkit_timestamp / 1_000_000

# Menghitung jam, menit, detik dan milidetik
formatted_time = str(datetime.timedelta(seconds=time_in_seconds))
print(formatted_time)
