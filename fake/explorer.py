from model.explorer import Explorer

_explorers = [
    Explorer(name = "Yvan Leroy",
            country = "CM",
            description = "Smart and athletic"),
    
    Explorer(name = "Ben theKrypto", 
            country = "DE",
            description = "resilient")
]

def get_all()->list[Explorer]:
    return _explorers

def get_one(name: str)-> Explorer:
    for _explorer in _explorers:
        if _explorer.name == name:
            return _explorer
    
    return None


def create(explorer: Explorer)->Explorer:
    return explorer    

def replace(explorer: Explorer)-> Explorer:
    return explorer

def modify(explorer: Explorer)->Explorer:
    return explorer

def delete(name: str)->bool:
    return None