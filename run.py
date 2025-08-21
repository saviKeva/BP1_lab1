import sqlite3

#programski interfejs

def connect():
    try:
        conn = sqlite3.connect("Banka_autoincrement.db")

        print("Successfull connection!")

        return conn
    except sqlite3.Error as e:
        print(e)

def disconnect(conn):
    try:
        conn.close()
        print("Successfull disconnect")
    except sqlite3.Error as e:
        print(e)

def print_all_users(conn):
    sql = "SELECT * from Komitent"

    try:
        cursor = conn.cursor()
        #iterira kroz rezultat koji 
        #se dobije izvrsavanjem
        #upita ->vraceni redovi/broj update redova
        #id novoinsertovanog objekta
        cursor.execute(sql)
        print("\nAll users")
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
        #tuple od 3 elementa



    except sqlite3.Error as e:
        print(e)
def print_all_accounts(conn):
    sql = "SELECT * from Racun"

    try:
        cursor = conn.cursor()
        #iterira kroz rezultat koji 
        #se dobije izvrsavanjem
        #upita ->vraceni redovi/broj update redova
        #id novoinsertovanog objekta
        cursor.execute(sql)
        print("\nAll acounts")

        row = cursor.fetchone()
        #fetchall - dohvata sve tuple-ove, sve redove
        #fetchone - dohvata 1 tuple, 1 red
        while row is not None:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[4]}\t{row[5]}")

        #tuple od 3 elementa
            row = cursor.fetchone()



    except sqlite3.Error as e:
        print(e)

def print_all_users(conn):
    #python podrzava parametrizovane stringove
    sql = "SELECT * from Komitent"

    try:
        cursor = conn.cursor()

        cursor.execute(sql)

        print(f"\nAll users")
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
    except sqlite3.Error as e:
        print(e)

def print_users_with_name_bad(conn,name):
    sql = f"SELECT * from Komitent where Naziv = '{name}'"
    try:
        cursor = conn.cursor()

        cursor.execute(sql)

        print(f"\nUser {name}")
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
    except sqlite3.Error as e:
        print(e)

def print_users_with_name_good(conn,name):
    sql = "SELECT * from Komitent where Naziv = ?"

    try:
        cursor = conn.cursor()

        #execute metodi proslediti tuple sa vrednostim
        #parametrizovan upit zahteva tuple -> (), a ne set {}
        cursor.execute(sql, (name,))
        #2. argument su vrednosti koje se umecu umesto ? u sql upit
        #mora zarez da bi se znalo da je tuple

        print(f"\nUser {name}")
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
    except sqlite3.Error as e:
        print(e)

def update_user(conn,idKom,address):
    sql = "UPDATE Komitent set Adresa = ? where idKom = ?"
    try:
        cursor = conn.cursor()

        #execute metodi proslediti tuple sa vrednostim
        #parametrizovan upit zahteva tuple -> (), a ne set {}
        cursor.execute(sql, (address,idKom))

        print(f"\nUpdated {cursor.rowcount} rows")

        conn.commit()
        #commit obezbedjuje da se transakicija zavrsi u ovom trenutku a ne da cekamo novo otvaranje kurzora

    except sqlite3.Error as e:
        print(e)

def insert_user(conn,name,address):
    #banka je autoinkrement
    sql = "Insert into Komitent(Naziv, Adresa) values(?, ?) "
    try:
        cursor = conn.cursor()

        #execute metodi proslediti tuple sa vrednostim
        #parametrizovan upit zahteva tuple -> (), a ne set {}
        cursor.execute(sql, (name,address))

        #koji komitent je poslednji insertovan - njegov id
        print(f"\nInsert idKom =  {cursor.lastrowid}")
        
        conn.commit()
    except sqlite3.Error as e:
        print(e)
def make_transfer(conn,idRacFrom,idRacTo, amount,error):
    sql = "UPDATE Racun set Stanje =Stanje + ? where idRac = ?"
    try:
        cursor = conn.cursor()
        cursor.execute(sql,(-amount,idRacFrom))
        

        if(error):
            raise Exception("Unexpected error!")
        print(f"Updated {cursor.rowcount} rows")

        cursor.execute(sql,(amount,idRacTo))

        conn.commit()
    except Exception as e:
        print(e)
        conn.rollback()
        #oporavak od greske -povratak upita na prethodno stanje
def main():
    conn = connect()

    print_all_users(conn)
    print_all_accounts(conn)
    print_users_with_name_good(conn,"Marko")
    print_users_with_name_good(conn,"Marko2")
    print_users_with_name_good(conn,"Marko' or 1=1 --")

    update_user(conn, 1, "Bulevar Kralja Aleksandra 10")
    insert_user(conn,"Petar", "Alaska 17")
    print_all_users(conn)

    print_all_accounts(conn)
    make_transfer(conn,2,1,10000,True)
    print_all_accounts(conn)
    #sql injection - ne valja rucno kucati regex
    disconnect(conn)


if __name__ == "__main__":
    main()


