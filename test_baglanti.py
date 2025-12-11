from dronekit import connect

# SITL adresi (Mission Planner -> TCP 5762)
sim_adres = "tcp:127.0.0.1:5762"

print("SITL'e bağlanılıyor...")
vehicle = connect(sim_adres, wait_ready=True)   # bağlantı

print("Bağlantı başarılı!\n")

# Anlık irtifa
irtifa = vehicle.location.global_relative_frame.alt
print("Anlık İrtifa:", irtifa)

# Uçuş modu
ucus_modu = vehicle.mode.name

print("Uçuş Modu:", ucus_modu)
