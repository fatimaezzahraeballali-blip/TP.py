from data import devices
#rechercher un equipement
def search_device(asset_id):
    for d in devices:
        if d["asset_id"]==asset_id:
            print(d)
            return
    print("Equipement introuvable")
#afficher l'équipement le plus ancien
def display_oldest_device():
    if not devices:
        print("L'inventaire est vide.")
        return
    oldest_year=min(d["purchase_year"]for d in devices)
    for d in devices:
        if (d["purchase_year"])==oldest_year:
            print(d)
            return
#afficher l'inventaire complet 
def display_devices():
    if not devices:
         print("L'inventaire est vide.")
         return
    for d in devices:
        print(d)
#afficher le type d'equipement le plus fréquent
def display_top_device_type():
    if not devices:
        print("l'inventaire est vide.")
        return
    counts={}
    for d in devices:
        dtype = d["device_type"]
        counts[dtype] = counts.get(dtype , 0)+1

    top_type=max(counts , key=counts.get)
    print(f"Le type le plus fréquent:{top_type}({counts[top_type]})")