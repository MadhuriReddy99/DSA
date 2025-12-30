queue=[]
queue.append(("Normal Patient",2))
queue.append(("Critical Patient",1))
queue.append(("Check-Up",3))
print(queue)
queue.sort(key=lambda x:x[1])
person,patient=queue.pop(0)
print(f"Serving: {person}")
print(queue)