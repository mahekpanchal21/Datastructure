shopping={"jewellery":2,"shoes":2,"jackets":3,"shirts":4}
print(shopping)
print(type(shopping))

print(shopping.keys())
print(shopping.values())
print(shopping.items())

#add items
shopping["bangles"]=3
print(shopping)

#delete items
shopping.pop("shoes")
print(shopping)

#changing items
shopping["shirts"]=5
print(shopping)