contects = {
    "Preeti": "9112867023",
    "Sanjana": "827867898",
    "Ankita":"9911234902",

}
contects["Kiran"] = '9910254786'
contects["ravi"] = ' 9987373892'
contects["Ankita"] = '9788667889'

print("Lookup Preeti:", contects.get("Preeti","Not found"))
print("Lookup Ankita:", contects.get("Ankita","Not found"))

for name, number in contects.items():
    print("contect:",name,"number:",number)

