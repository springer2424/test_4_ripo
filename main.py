from fastapi import FastAPI,HTTPException


app = FastAPI()

@app.get("/")
def read_root():
    return {"msg":"hi from test"} 


@app.get("/test/{name}")
def get_user_name(name:str):
    with open("names.txt", "a") as f:
        f.write(name)

    return {"msg":"saved user"}     

def get(messig:str,off):
    leters = ["A","B","C","D","E","F","G","H","I","G","K","L","M","N","O","P","Q","R","S","T","W","V","Y","X","Z"]
    liststr = ""
    messig = messig.upper()
    for ch in messig:
        liststr += ch
    a= ""
    for i in liststr:
        x = leters.index(i)
        if (x + off) < len(leters) -1:
            a += leters[x + off]
        else:
            f =  (x + off) % len(leters)
            a += leters[f]
    return a
def bty(messig:str,off):
    leters = ["A","B","C","D","E","F","G","H","I","G","K","L","M","N","O","P","Q","R","S","T","W","V","Y","X","Z"]
    liststr = ""
    messig = messig.upper()
    for ch in messig:
        liststr += ch
    a= ""
    for i in liststr:
        x = leters.index(i)
        
        a += leters[x - off]
 
    return a

@app.post("/caesar")
def body_incripting(body:dict):
    if body["mode"] == "encrypt":
        return { "encrypted_text":get(body["text"],body["offset"])}
    else:
        return { "encrypted_text":bty(body["text"],body["offset"])}
        
@app.get("/fence/encrypt")
def jgrlkjg(fhjf:dict):
    return {}

@app.post("/fence/decrypt ")
def fjhg(kkhgfjhlkf:dict):
    return {}