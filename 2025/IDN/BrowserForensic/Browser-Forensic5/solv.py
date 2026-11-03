from datetime import datetime, timedelta

# Ganti dengan timestamp yang kamu inginkan
webkit_timestamp = 13390724280712417

# Epoch WebKit (mulai dari 1601-01-01)
webkit_epoch_start = datetime(1601, 1, 1)

# Konversi ke waktu nyata
converted_time = webkit_epoch_start + timedelta(microseconds=webkit_timestamp)

# Format ke HH:MM:SS.mmm
formatted_time = converted_time.strftime('%H:%M:%S.%f')[:-3]
print(formatted_time)
