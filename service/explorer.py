from model.explorer import Explorer
import fake.explorer as data

def get_all()->list[Explorer]:
    return data.get_all()

def get_one(name)->Explorer|None:
    return data.get_one(name)

def create(explorer: Explorer)-> Explorer:
    return data.create(explorer)

def modify(id, explorer: Explorer)-> Explorer:
    return data.modify(id, explorer)

def replace(id, explorer: Explorer)-> Explorer:
    return data.replace(id, explorer)

def delete(id, explorer: Explorer)->bool:
    return data.delete(id)