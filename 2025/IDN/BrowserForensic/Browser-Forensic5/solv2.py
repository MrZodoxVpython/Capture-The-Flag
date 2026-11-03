# Webkit timestamp dalam mikrodetik
webkit_timestamp = 13390724292042433

# Mengonversi ke detik
time_in_seconds = webkit_timestamp / 1_000_000

# Menghitung jam, menit, detik dan milidetik
import datetime

# Waktu dalam detik
time_in_seconds = datetime.timedelta(seconds=time_in_seconds)

# Format XX:XX:XX.XXX
formatted_time = str(time_in_seconds)
formatted_time
