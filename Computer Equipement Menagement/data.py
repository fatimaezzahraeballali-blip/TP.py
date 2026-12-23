import os
devices=[ 
    {  "asset_id": "101" ,
       "device_type": "Ordinateur",
       "brand": "Lenovo",
       "assigned_departement": "Administration",
       "purchase_year": 2020,
       "condition": "Bon",
    },
    { 
       "asset_id": "78",
       "device_type": "Smart_phone",
       "brand": "Redmi",
       "assigned_departement": "Direction",
       "purchase_year": 2024,
       "condition":"à réparer",
    },
    {
        "asset_id": "212",
        "device_type": "Imprimante",
        "brand": "HP",
        "assigned_departement": "Secretariat",
        "purchase_year": 2021,
        "condition":"neuf",
    }
    ]
def load_devices():
    if not os.path.exists("computer.txt"):
        return

    devices.clear()

    with open("computer.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")

            if len(data) == 6:
                device = {
                    "asset_id": int(data[0]),
                    "device_type": data[1],
                    "brand": data[2],
                    "assigned_department": data[3],
                    "purchase_year": int(data[4]),
                    "condition": data[5]
                }

                devices.append(device)

def save_devices():
    with open("computer.txt", "w") as f:
        for d in devices:
            line = f"{d['asset_id']},{d['device_type']},{d['brand']},{d['assigned_department']},{d['purchase_year']},{d['condition']}\n"
            f.write(line)