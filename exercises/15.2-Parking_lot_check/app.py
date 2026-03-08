parking_state = [
  [1,1,1],
  [0,0,0],
  [1,1,2]
]

# Your code here
def get_parking_lot(dic):

  disponible=0
  ocupado=0
  for i in dic:
        for x in i:
            if x==2:
               disponible=disponible+1
            elif x==1:
                ocupado=ocupado+1
          
  total=disponible+ocupado

  return {
        "total_slots":total,
        "available_slots":disponible,
        "occupied_slots":ocupado
    }
print(get_parking_lot(parking_state))