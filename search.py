daftar_nama = [
    {
        "nama" : "Budi",
        "kelas": 3
    },
    
    {
        "nama" : "Rari",
        "kelas": 4
    },
    
    {
        "nama" : "Rui",
        "kelas": 6
    },
]
input_user = input("search..")

def search(search, data):
    found = False
    for name in data:
        if search.lower() in name["nama"].lower():
            print([name])
            found = True
            
    if not found:
        print("not found")
            
            
search(input_user, daftar_nama)


