import sqlite3
def connect():
    try:
        db = sqlite3.connect("Banka_autoincrement.db")
        
        return db
    except Exception as e:
        print(e)
        

def close(db):
    try:
        db.close()
        print("Disconnect")
    except Exception as e:
        print(e)
        

def print_col_names(cursor):
    for opis in cursor.description:
        print(f'{opis[0]}\t', end="")
        #end određuje šta će se ispisati na kraju svakog poziva print() funkcije umesto
        # podrazumevanog novog reda (\n)

def print_rows(cursor):
    print("\n", end ="")
    
    for row in cursor.fetchall():
        for col in row:
            print(f'{col}\t',end ="")
        print("\n",end ="")
        
def print_racuni(db):
    sql = "Select * from Racun"
    try:
        cursor=db.cursor()
        cursor.execute(sql)
        print_col_names(cursor)
        print_rows(cursor)
    except Exception as e:
        print(e)
        
def print_stavke(db):
    sql = "Select * from Stavka"
    try:
        cursor = db.cursor()
        cursor.execute(sql)
        print_col_names(cursor)
        print_rows(cursor)
    except sqlite3.Error as e:
        print(e)

def print_uplate(db):
    sql = "Select * from Uplata"
    try:
        cursor = db.cursor()
        cursor.execute(sql)
        print_col_names(cursor)
        print_rows(cursor)
    except sqlite3.Error as e:
        print(e)       


def printRacuneSaDozvMinusom(db):
    sql = "SELECT * from Racun where DozvMinus is not null"
    try:
        cursor = db.cursor()
        cursor.execute(sql)
        for desc in cursor.description:
            print(f'{desc[0]} ', end = "")
        print()
        
        for row in cursor in cursor.fetchall():
            for col in row:
                print(f'{col}\t',end = "")
            print()
    except Exception as e:
        print(e)
        
def dohvati_stanje(db,IdFil,IdRac):
    racun = "select Stanje from Racun where idFil = ? and IdRac =?"
    try:
        cursor = db.cursor()
        
        cursor.execute(racun,(IdFil,IdRac,))
        row = cursor.fetchone()
        stanje = row[0]
        return stanje
    except sqlite3.Error as e:
        print("Doslo je do greske pri proveri stanja")
        print(e)
        return -1
        
        
def dohvati_Status(db,IdFil,IdRac):
    sql = "select Status from Racun where idRac = ? and idFil = ?"
    try:
        cursor = db.cursor()
        cursor.execute(sql, (IdRac,IdFil,))
        row = cursor.fetchone()
        return row[0]
    except sqlite3.Error as e:
        print("Doslo je do greske pri proveri stanja")
        print(e)
        
def dohvati_max_idStavke(db):
    idS = "select coalesce(max(IdSta),-1) +1 from Stavka"
    
    try:
        maxId =-1
        cursor = db.cursor()
        cursor.execute(idS)
        row = cursor.fetchone()
        return row[0]
        
    except sqlite3.Error as e:
        print("Greska pri dohvatanju IdStavke")
        print(e)
        return -1
        
def dohvati_max_RB(db,IdRac, IdFil):
    RB = "select coalesce(max(IdSta),-1) +1 from Stavka where IdRac = ? and IdFil = ?"
    
    try:
        cursor = db.cursor()
        cursor.execute(RB,(IdRac, IdFil,))
        row = cursor.fetchone()
        return row[0]
    except sqlite3.Error as e:
        print("Greska pri dohvatanju maxRB")
        print(e)
        return -1
    
def uplati_na_racun(db,IDfil,IdRac,Iznos):
    racun = "UPDATE Racun set Stanje = Stanje + ?, BrojStavki = BrojStavki + 1, Status =? where idFil = ? and idRac = ?"
    stavka = "INSERT into Stavka (RedBroj,Iznos,IdFil,IdRac,Datum,Vreme) VALUES(?, ?, ?, ?, CURRENT_DATE, strftime('%H:%M','now'))"
    uplata = "Insert into Uplata (IdSta, Osnov) VALUES(?, ?)"
    try:
        stanjeOld = dohvati_stanje(db,IDfil,IdRac)
        stanjeNew = stanjeOld + Iznos
        cursor = db.cursor()
        
        
        
        
        if(stanjeOld!=stanjeNew):
            print("Stanje racuna je promenjeno!")
            status = dohvati_Status(db,IDfil,IdRac)
            if(status == 'U'):
                
                raise Exception("Racun ugasen! Ne moze se izvrsiti uplata!")
            if(status == 'B' and stanjeNew >=0):
                print("Status racuna je promenjen! Racun je sada aktivan!")
                
                
                cursor.execute(racun,(Iznos,'A',IDfil,IdRac, ))
                
            elif(status == 'B' and stanjeNew<0):
                print("Racun je i dalje blokiran!")
            
                cursor.execute(racun,(Iznos,'B', IDfil,IdRac,))
            else:
                print("Racun je i dalje aktivan!")
                
                cursor.execute(racun,(Iznos,'A', IDfil,IdRac,))
            
        stavka = "Insert into Stavka (RedBroj, Iznos,IdFil,IdRac,Datum,Vreme) VALUES(?, ?, ?,?, CURRENT_DATE, strftime('%H:%M','now'))"
        uplata ="Insert into Uplata (IdSta, Osnov) VALUES(?, ?)"
        
        
        cursor.execute(stavka, (dohvati_max_RB(db,IdRac,IDfil),Iznos,IDfil,IdRac,))
        idSt =cursor.lastrowid
        
        cursor.execute(uplata,(idSt,"Uplata"))
        
        db.commit()
        print("Broj azuriranih redova: ",  cursor.rowcount)
        print("Uspesno izvrseno")
        return True
    except sqlite3.Error as e:
        print("Greska pri uplati")
        print(e)
        db.rollback()
        return False
        


    
    
    
def zadatak1(idFil, idKom, dozvMinus, suma, db):
    racun = "Insert into Racun (Status, BrojStavki, DozvMinus, Stanje, IdFil, IdKom) VALUES(?, ?, ?, ?, ?, ?)"
    stavka = "Insert into Stavka (RedBroj, Iznos, IdFil, IdRac, Datum, Vreme) VALUES(1,?,?,?,CURRENT_DATE, strftime('%H:%M', 'now'))"
    uplata = "Insert into Uplata (IdSta, Osnov) VALUES(?,?)"
    
    try:
        cursor = db.cursor()
        cursor.execute(racun,('A',1 ,dozvMinus,suma,idFil,idKom))
        idRac = cursor.lastrowid
        
        cursor.execute(stavka,(suma,idFil,idRac))
        idUpl = cursor.lastrowid
        
        cursor.execute(uplata,(idUpl,'Uplata'))
        idRac = cursor.lastrowid
        
        db.commit()
        print("Uspesno izvrseno")
        return True
    except Exception as e:
        print("Doslo je do greske")
        db.rollback()
        return False
    
    
if __name__ == "__main__":
    print("Pocetak")
    db = connect()
    print_racuni(db)
    print_stavke(db)
    print_uplate(db)   
    #zadatak(2,5,1,1000,db)
    uplati_na_racun(db,1,2,13000)
    print_racuni(db)
    print_stavke(db)
    print_uplate(db)
    db.close()
        
            