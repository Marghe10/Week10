from database.DAO import DAO

class Model:
    def __init__(self):
        pass

    def get_luoghi(self):
    # deve prendere i luoghi dal database
        return DAO.read_all_luoghi() # funzione gia presente nel DAO, la devo solo chiamare
    # per controllare se funziona posso creare un nuovo foglio python che chiamo tipo prova model e vedere se funziona