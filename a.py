import base64
with open("josue-valencia-pOwKTIgjKjU-unsplash.jpg","rb") as k :
    i = k.read()
    e = base64.b64encode(i).decode()
    r = f"data:image/jpg;base64,{e}"
    with open("t.txt","w") as o:
        o.write(r)