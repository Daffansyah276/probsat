import matplotlib.pyplot as plt

# Data
samples = list(range(1, 11))
ping_kamar = [27, 18, 23, 22, 20, 23, 29, 30, 30, 15]
ping_parkiran = [14, 13, 14, 21, 14, 29, 14, 15, 13, 15]

# Create Plot
plt.figure(figsize=(10, 6))
plt.plot(samples, ping_kamar, marker='o', linestyle='-', color='#1f77b4', label='Kamar (Indoor)', linewidth=2)
plt.plot(samples, ping_parkiran, marker='s', linestyle='--', color='#ff7f0e', label='Parkiran (Outdoor)', linewidth=2)

# Annotate the Spike/Anomaly
plt.annotate('Anomali (Z-Score = 2.60)', xy=(6, 29), xytext=(6, 35),
             arrowprops=dict(facecolor='red', shrink=0.05),
             fontsize=10, color='red', ha='center')

# Formatting
plt.title('Perbandingan Fluktuasi Latensi (Ping) di Dua Lokasi', fontsize=14)
plt.xlabel('Nomor Sampel Pengujian', fontsize=12)
plt.ylabel('Latensi Ping (ms)', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()
plt.xticks(samples)
plt.ylim(0, 40)

# Save plot
plt.tight_layout()
plt.show()