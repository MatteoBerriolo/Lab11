from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
    Contiene tutte le query al database. Ogni funzione restituisce dati già
    pronti per il Model, senza logica di grafo.
    """

    @staticmethod
    def get_stazioni():
        """
        Legge tutte le stazioni dal database.
        :return: lista di oggetti Stazione
        """
        conn = DBConnect.get_connection()
        result = []
        # dictionary=True: ogni riga è un dizionario {"nome_colonna": valore}
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM stazione")
        for row in cursor:
            # **row trasforma il dizionario in argomenti: Stazione(id=..., nome=..., ...)
            result.append(Stazione(**row))
        # Chiudiamo sempre cursore e connessione: il pool ha solo 3 connessioni
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_tratte(anno):
        """
        Legge le tratte inaugurate fino all'anno indicato (compreso).
        :param anno: anno limite
        :return: lista di tuple (id_stazione1, id_stazione2), una per tratta
        """
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        # %s è il segnaposto del parametro: non scrivere mai l'anno direttamente
        # nella stringa (rischio di SQL injection)
        query = "SELECT id_stazione1, id_stazione2 FROM tratta WHERE anno <= %s"
        # (anno,) con la virgola: i parametri devono essere passati come tupla
        cursor.execute(query, (anno,))
        for row in cursor:
            result.append((row["id_stazione1"], row["id_stazione2"]))
        cursor.close()
        conn.close()
        return result