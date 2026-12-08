from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_all_stazioni():
        """
        Recupera tutte le stazioni dalla tabella 'stazione'.
        :return: dizionario {id_stazione: oggetto Stazione}
        """
        from model.stazione import Stazione

        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True, buffered=True)
        query = """ SELECT * FROM stazione """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=bool(row["attiva"])
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_all_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_fino_ad_anno(anno_max: int):
        """
        Recupera tutte le tratte inaugurate fino all'anno selezionato (anno <= anno_max).
        :param anno_max: anno limite selezionato dall'utente (es. 1960)
        :return: lista di tuple (id_stazione1, id_stazione2)
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True, buffered=True)
        query = """
                SELECT id_stazione1, id_stazione2
                FROM tratta
                WHERE anno <= %s
            """
        try:
            cursor.execute(query, (anno_max,))
            for row in cursor:
                result.append((row["id_stazione1"], row["id_stazione2"]))
        except Exception as e:
            print(f"Errore durante la query get_tratte_fino_ad_anno: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


