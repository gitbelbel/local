from django.db import connection
import MySQLdb

def my_custom_sql(self):
    with connection.cursor() as cursor:
        cursor.execute("UPDATE bar SET foo = 1 WHERE baz = %s", [self.baz])
        cursor.execute("SELECT foo FROM bar WHERE baz = %s", [self.baz])
        row = cursor.fetchone()

    return row




# Agences par etab
def reqAgenceEtab222():
    req =   "SELECT etabs.name as etab, Count(agences.id) as nbAgence FROM  agences Inner Join etabs ON etabs.id = agences.etab_id " +       " WHERE agences.region_id =  '10' GROUP BY agences.etab_id,etabs.name  ORDER BY  etabs.ordre ASC"

    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="dj5") 

    # you must create a Cursor object. It will let
    #  you execute all the queries you need
    cur = db.cursor()
     # Use all the SQL you like
    cur.execute(req)
    query = cur.fetchall()
    cur.close()
    return query

# Agences par etab
def reqAgenceEtab():
    req =   "SELECT etabs.id as etab_id, etabs.name as etab, Count(agences.id) as nbAgence FROM  agences Inner Join etabs ON etabs.id = agences.etab_id " +       " WHERE agences.region_id =  '10' GROUP BY agences.etab_id,etabs.name  ORDER BY  etabs.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query




# Agences par etab
def reqAgenceLiaison():
    req =   "SELECT liaisons.id as item, liaisons.name as item, Count(agences.id) as nbAgence FROM  agences Inner Join liaisons ON liaisons.id = agences.liaison_id " +       " WHERE agences.region_id =  '10' GROUP BY agences.liaison_id, liaisons.name  ORDER BY  liaisons.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query


# Agences par Statutagence
def reqAgenceStatuagence():
    req =   "SELECT statutagences.id as item,statutagences.name as item, Count(agences.id) as nbAgence FROM  agences Inner Join statutagences ON statutagences.id = agences.statutagence_id " +   " WHERE agences.region_id =  '10' GROUP BY agences.statutagence_id, statutagences.name  ORDER BY  statutagences.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query


# Agences par Groupement
def reqAgenceGroupement():
    req =   "SELECT groupements.id as item,groupements.name as item, Count(agences.id) as nbAgence FROM  agences Inner Join groupements ON groupements.id = agences.groupement_id " +   " WHERE agences.region_id =  '10' GROUP BY agences.groupement_id, groupements.name  ORDER BY  groupements.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query


# Agences par Province
def reqAgenceProvince():
    req =   "SELECT provinces.id as item,provinces.name as item, Count(agences.id) as nbAgence FROM  agences Inner Join provinces ON provinces.id = agences.province_id " + " WHERE agences.region_id =  '10' GROUP BY agences.province_id, provinces.name  ORDER BY  provinces.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query


# Agences par Axe
def reqAgenceAxe():
    req =   "SELECT axes.id as item,axes.name as item, Count(agences.id) as nbAgence FROM  agences Inner Join axes ON axes.id = agences.axe_id " +  " WHERE agences.region_id =  '10' GROUP BY agences.axe_id, axes.name  ORDER BY  axes.ordre ASC"
    with connection.cursor() as cursor:
        cursor.execute(req) 
        query = cursor.fetchall()
    return query