from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """


    # ottengo dal database tutte le tratte fino all'anno passato come parametro
    # e le salvo in una lista di oggetti Tratta
    @staticmethod
    def get_tratte(anno):
        try:
            conn = DBConnect.get_connection()
            try:
                cursor = conn.cursor(dictionary=True)
                query = """
                            select id_stazione1, id_stazione2
                            from tratta
                            where anno <= %s
                        """
                cursor.execute(query, (anno,))

                result = []
                for row in cursor:
                    tratta = Tratta(row['id_stazione1'], row['id_stazione2'])
                    result.append(tratta)

                return result

            finally:
                cursor.close()
        finally:
            conn.close()


    #Ottengo dal database tutte le stazioni e le salvo in una lista
    #di oggetti Stazione
    @staticmethod
    def get_stazioni():
        try:
            conn = DBConnect.get_connection()
            try:
                cursor = conn.cursor(dictionary=True)
                query = """
                            select *
                            from stazione
                        """
                cursor.execute(query)

                result = []
                for row in cursor:
                    stazione = Stazione(row['id'], row['nome'], row['localita'])
                    result.append(stazione)

                return result

            finally:
                cursor.close()
        finally:
            conn.close()







    # TODO


