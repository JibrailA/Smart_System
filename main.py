import tkinter as tk
from datetime import datetime
import requests

# Kleuren
achtergrond = "#FFFFFF"
kaart = "#FFFFFF"
wit = "#222222"
groen = "#164B3D"
lichtgroen = "#E2F0E9"
blauw = "#164B3D"
subtekst = "#666666"
rand = "#333333"
rood = "#C83D3D"

# Instellingen
max_regen = 5
totale_regen = 0

# Venster
venster = tk.Tk()
venster.title("Smart Farm Dashboard")
venster.geometry("750x450")
venster.configure(bg=achtergrond)

#Zijbar

zijbar = tk.Frame(
    venster,
    bg = rand,
    width = 50

)
zijbar.pack(
    side="left",
    fill="y"
)

# Frame voor de tijd rechtsboven
header = tk.Frame(venster, bg=achtergrond)
header.pack(fill="x", padx=25, pady=(15, 0))

klok_label = tk.Label(
    header,
    text="",
    font=("Arial", 10),
    fg=subtekst,
    bg=achtergrond
)
klok_label.pack(side="right")



# Titel
titel = tk.Label(
    venster,
    text="SMART FARM",
    font=("Arial", 24, "bold"),
    fg=wit,
    bg=achtergrond
)
titel.pack(pady=(35, 5))

subtitel = tk.Label(
    venster,
    text="Dashboard",
    font=("Arial", 11),
    fg=subtekst,
    bg=achtergrond
)
subtitel.pack(pady=(0, 35))

# Kaarten naast elkaar
frame = tk.Frame(venster, bg=achtergrond)
frame.pack(fill="x", padx=25)

# KAART 1: STATUS
status_kaart = tk.Frame(
    frame,
    bg=lichtgroen,
    width=210,
    height=180,
    highlightbackground=groen,
    highlightthickness=1
)
status_kaart.pack(side="left", expand=True, fill="both", padx=8)
status_kaart.pack_propagate(False)

tk.Label(
    status_kaart,
    text="SYSTEEMSTATUS",
    font=("Arial", 11, "bold"),
    fg=subtekst,
    bg=lichtgroen
).pack(pady=(25, 15))

status_label = tk.Label(
    status_kaart,
    text="● Actief",
    font=("Arial", 22, "bold"),
    fg=groen,
    bg=lichtgroen
)
status_label.pack()

status_omschrijving = tk.Label(
    status_kaart,
    text="Systeem operationeel",
    font=("Arial", 10),
    fg=subtekst,
    bg=lichtgroen
)
status_omschrijving.pack(pady=8)

# KAART 2: TEMPERATUUR
temperatuur_kaart = tk.Frame(
    frame,
    bg=kaart,
    padx=25,
    pady=20,
    highlightbackground=rand,
    highlightthickness=1
)
temperatuur_kaart.pack(side="left", expand=True, fill="both", padx=8)

tk.Label(
    temperatuur_kaart,
    text="TEMPERATUUR",
    font=("Arial", 11, "bold"),
    fg=subtekst,
    bg=kaart
).pack(pady=(5, 0))

temperatuur_label = tk.Label(
    temperatuur_kaart,
    text="Laden...",
    font=("Arial", 24, "bold"),
    fg=wit,
    bg=kaart
)
temperatuur_label.pack(pady=10)

# KAART 3: NEERSLAG
regen_kaart = tk.Frame(
    frame,
    bg=kaart,
    padx=25,
    pady=20,
    highlightbackground=rand,
    highlightthickness=1
)
regen_kaart.pack(side="left", expand=True, fill="both", padx=8)

tk.Label(
    regen_kaart,
    text="NEERSLAG KOMENDE 24 UUR",
    font=("Arial", 11, "bold"),
    fg=subtekst,
    bg=kaart
).pack(pady=(5, 0))

regen_label = tk.Label(
    regen_kaart,
    text="Laden...",
    font=("Arial", 24, "bold"),
    fg=wit,
    bg=kaart
)
regen_label.pack(pady=10)


stad_venster = tk.Entry

# Datum en tijd bijwerken
def update_tijd():
    tijd = datetime.now().strftime("%H:%M:%S")

    klok_label.config(text=tijd)

    venster.after(1000, update_tijd)


# Systeemstatus aanpassen
def controleer_regen():
    if totale_regen > max_regen:
        status_label.config(
            text="● Uit",
            fg=rood
        )

        status_omschrijving.config(
            text="Te veel regen verwacht"
        )

    else:
        status_label.config(
            text="● Actief",
            fg=groen
        )

        status_omschrijving.config(
            text="Systeem operationeel"
        )


# Weersgegevens ophalen
def haal_weer_op():
    global totale_regen

    try:
        url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": 52.0907,
            "longitude": 5.1214,
            "current": ["temperature_2m"],
            "hourly": ["precipitation"],
            "forecast_hours": 24,
            "timezone": "Europe/Amsterdam"
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        temperatuur = data["current"]["temperature_2m"]
        regen_per_uur = data["hourly"]["precipitation"]

        totale_regen = sum(regen_per_uur)

        temperatuur_label.config(
            text=f"{temperatuur} °C"
        )

        regen_label.config(
            text=f"{totale_regen:.1f} mm"
        )

        # Controleer de systeemstatus na ophalen van het weer
        controleer_regen()

    except Exception:
        temperatuur_label.config(text="Niet beschikbaar")
        regen_label.config(text="Niet beschikbaar")

        status_label.config(
            text="● Onbekend",
            fg=rood
        )

        status_omschrijving.config(
            text="Weersgegevens niet beschikbaar"
        )

    venster.after(600000, haal_weer_op)


# Functies starten
update_tijd()
haal_weer_op()

# Programma starten
venster.mainloop()
