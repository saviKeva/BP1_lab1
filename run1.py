import sqlite3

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
        
        cursor.execute(sql)
        print("\nAll users")
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
            
    except sqlite3.Error as e:
        print(e)
        
def print_all_accounts(conn):
    sql = "SELECT * from Racun"
    
    try:
        cursor = conn.cursor()
        cursor.execute(sql)
        print("\nAll accounts")
        
        row = cursor.fetchone()
        
        while row is not None:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}\t{row[5]}")
            
            row = cursor.fetchone()
    except sqlite3.Error as e:
        print(e)
        

def print_users_with_name_good(conn, name):
    sql = "SELECT * from Komitent where Naziv = ?"
    
    try:
        cursor = conn.cursor()
        
        cursor.execute(sql,(name, ))
        
        print(f"\nUser {name}")
        
        for row in cursor.fetchall():
            print(f"{row[0]}\t{row[1]}\t{row[2]}")
    except sqlite3.Error as e:
        print(e)
        
def get_stavka_max_rb(conn, idRac):
    
    sql = "SELECT COALESCE(max(rb),0) from Uplata join Racun(on IdRac) where Uplata.IdFil = St"
        
        
def update_user(conn,idKom,address):
    sql = "UPDATE Komitent set Adresa = ? where idKom = ?"
    try:
        cursor = conn.cursor()
        
        cursor.execute(sql,(address,idKom))
        
        print(f"\nUpdated {cursor.rowcount} rows")
        
        conn.commit()
    except sqlite3.Error as e:
        print(e)
        
def insert_user(conn,name,address):
    
        sql = "Insert into Komitent(Naziv,Adresa) values(?,?)"
        try:
            cursor = conn.cursor()
            
            cursor.execute(sql,(name,address))
            
            print(f"\nInsert idKom = {cursor.lastrowid}")
            
            conn.commit()
        except sqlite3.Error as e:
            print(e)
def delete_user(conn):
    
        sql = "Delete from Komitent where idKom = ?"
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT idKom FROM Komitent ORDER BY idKom DESC LIMIT 1")
            row = cursor.fetchone()
            cursor.execute(sql,(row[0],))
            
            print(f"\nDeleted idKom = {row[0]}")
            
            conn.commit()
        except sqlite3.Error as e:
            print(e + "when deleting")
            
def make_transfer(conn,idRacFrom,idRacTo,amount,error):
    sql = "UPDATE Racun set Stanje = Stanje + ? where idRac = ?"
    try:
        cursor  = conn.cursor()
        cursor.execute(sql,(-amount,idRacFrom))
        
        if(error):
            raise Exception("Unexpected error!")
        print(f"Updated {cursor.rowcount} rows")
        
        cursor.execute(sql,(amount,idRacTo))
        
        conn.commit()
        
    except Exception as e:
        print(e)
        conn.rollback()
        
def main():
    conn = connect()
    
    print_all_users(conn)
    print_all_accounts(conn)
    
    print_users_with_name_good(conn,"Marko")
    
    #update_user(conn,1,"Bulevar Kralja Aleksandra 10")
    
    #insert_user(conn,"Petar","Alaska 17")
    #print_all_users(conn)
    
    # delete_user(conn)
    # print_all_users(conn)
    
    # print_all_accounts(conn)
    
    # make_transfer(conn,2,1,10000, False)
    # print_all_accounts(conn)
    
    disconnect(conn)
        
    
    
if __name__ == "__main__":
    main()