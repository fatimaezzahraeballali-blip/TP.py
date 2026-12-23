import data
def existe(asset_id):
    global devices
    for i in range (len(data.devices)):
       if  data.devices[i]["asset_id"]==asset_id:
        return i
    return -1


def    add_device(device) :
    p=existe(device["asset_id"])
    if p>=0:
        print("impossible d'ajouter  device  deja existe" )

    else:
        data.devices.append(device)
        print("device ajoutee")


 
def delete_device(asset_id):
    p=existe(asset_id)
    if p>=0:
        del data.devices[p]
        print("device  supprime")
    else:
        print("device  n'existe pas ")
        



def update_device_condition(asset_id, condition):
    p=existe(asset_id)
    if p>=0:
        if condition == "neuf"or condition=="bon" or condition=="à réparer":
            data.devices[p]["condition"]=condition
            print(" condition modifiée ")
        else:
            print("condition invalide")
    else:
        print("device n'existe pas ")