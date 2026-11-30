from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_filiali():
        #recupera tutte le filiali dalla tabella "filiale" del database
        cnx=DBConnect.get_connection()
        result={}
        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor=cnx.cursor(dictionary=True, buffered=True)
        query= """SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale= Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"],
                )
                result[filiale.id]=filiale
        except Exception as e:
            print(f"Errore durante la query get_all_filiali : {e}")
            result= None

        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    def get_collegamenti_medi(id_map_filiali:dict):

        #aggrega i bonifici tra coppie di filiali indipendentemente dalla direzione calcolando
        #calcolando l'importo medio di ciascun collegamento

        cnx=DBConnect.get_connection()
        result=[]
        if cnx is None:
            print("Errore di connessione al database")
            return None

        cursor=cnx.cursor(dictionary=True, buffered=True)
        query=""" 
            SELECT 
                LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                AVG(importo) AS importo_medio
            FROM bonifico
            WHERE id_filiale_origine != id_filiale_destinazione
            GROUP BY f1, f2
        """
        try:
            cursor.execute(query)
            for row in cursor:
                f1=id_map_filiali.get(row["f1"])
                f2=id_map_filiali.get(row["f2"])
                if f1 is not None and f2 is not None:
                    result.append((f1, f2, float(row["importo_medio"])))
        except Exception as e:
            print("Errore durante la query get_collegamenti_medi : {e}")
            result= None

        finally:
            cursor.close()
            cnx.close()
        return result