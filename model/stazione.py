from dataclasses import dataclass


@dataclass(frozen=True)
class Stazione:
    """
    Rappresenta una riga della tabella `stazione`.
    I nodi del grafo sono oggetti di questa classe.

    - Gli attributi hanno gli stessi nomi delle colonne del database, per poter
      fare Stazione(**row) nel DAO.
    - frozen=True rende l'oggetto non modificabile e "hashable": NetworkX usa i nodi
      come chiavi di dizionario, quindi senza frozen darebbe errore.
    """
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: bool

    def __str__(self):
        # Usato dalla UI quando scrive f"{stazione}": mostra solo il nome
        return self.nome