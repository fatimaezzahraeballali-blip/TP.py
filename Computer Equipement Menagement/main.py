from data import devices,load_devices,save_devices
from management import add_device, delete_device, update_device_condition
from display import search_device, display_oldest_device, display_devices, display_top_device_type

def display_menu():
    print("\n===== Computer Equipment Management System =====")
    print("1. Ajouter un equipement")
    print("2. Supprimer un equipement")
    print("3. Rechercher un equipement")
    print("4. Afficher l'equipement le plus ancien")
    print("5. Afficher l'inventaire complet")
    print("6. Modifier l'etat d'un equipement")
    print("7. Afficher le type le plus frequent")
    print("0. Quitter")
    print("================================================")


def main():
    load_devices()
    while True:
        display_menu()
        choix = input("Choisissez une option : ")
        match choix:
           case "1":
            print("\n--- Ajouter un equipement ---")
            asset_id = int(input("Numero d'inventaire (asset_id) : "))
            device_type = input("Type d'equipement : ")
            brand = input("Marque : ")
            assigned_department = input("Service affectataire : ")
            purchase_year = int(input("Annee d'achat : "))
            condition = input("Etat (neuf / bon / a reparer) : ")

            device = {
                "asset_id": asset_id,
                "device_type": device_type,
                "brand": brand,
                "assigned_department": assigned_department,
                "purchase_year": purchase_year,
                "condition": condition
            }
            add_device(device)
           case "2":
            asset_id = int(input("Numero d'inventaire a supprimer : "))
            delete_device(asset_id)

           case "3":
        
            asset_id = int(input("Numero d'inventaire a rechercher : "))
            search_device(asset_id)

           case"4":
            print("Test choix 4")
            display_oldest_device()

           case "5":
            display_devices()

           case "6":
            asset_id = int(input("Numero d'inventaire : "))
            condition = input("Nouvel etat (neuf / bon / a reparer) : ")
            update_device_condition(asset_id, condition)

           case "7":
            display_top_device_type()

           case "0":
            save_devices()
            print("Au revoir !")
            break
           case _:
            print("choix invalide!")
if __name__ == "__main__": 
  main()