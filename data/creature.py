from init import curs, conn
from model.creature import Creature

curs.execute("""create table if not exists creatures(
                name text primary key,
                description text,
                country text,
                area text,
                aka text)""")


def row_to_model(row: tuple)->dict:
    name, description, country, area, aka = row
    return Creature(name, description, country, area, aka)

def model_to_dict(creature: Creature)->dict:
    return creature.dict()

def get_one(name: str)->Creature:
    qry = "select * from creatures where name=:name"
    params = {"name": name}
    curs.execute(qry,  params)
    return row_to_model(curs.fetchone())

def get_all()->list[Creature]:
    qry = "select * from creatures"
    curs.execute(qry)
    return [row_to_model(row) for row in curs.fetchall()]


def create(creature: Creature)->Creature:
    qry = """insert into creatures values (:name, :description, :country, :area, :aka)"""
    params = model_to_dict(creature)
    curs.execute(qry, params)
    return get_one(creature.name)
    
def modify(creature: Creature)->Creature:
    qry = """update creatures
            set country =:country,
                name = :name,
                description=:description,
                area=:area,
                aka=:aka
            where name=:name_origin"""
            
    params = model_to_dict(creature)
    params["name_origin"] = creature.name
    _ = curs.execute(qry, params)
    return get_one(creature.name)

def delete(creature: Creature):
    qry = "delete from creatures where name=::name"
    params = {'name': creature.name}
    res = curs.execute(qry, params)
    return bool(res)
    
