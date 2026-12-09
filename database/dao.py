from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM stazione """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=float(row["altitudine"]),
                    binari=int(row["binari"]),
                    attiva=bool(row["attiva"])
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_fino_anno(year: int):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM tratta WHERE anno <= %s """
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                tratta = Tratta(
                    id=row["id"],
                    id_stazione1=row["id_stazione1"],
                    id_stazione2=row["id_stazione2"],
                    distanza=float(row["distanza"]),
                    tipo=row["tipo"],
                    durata=row["durata"],
                    anno=int(row["anno"])
                )
                result.append(tratta)
        except Exception as e:
            print(f"Errore durante la query get_tratte_fino_anno: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result