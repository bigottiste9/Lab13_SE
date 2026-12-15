import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear()  # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {len(grafo.nodes)}, numero di archi: {len(grafo.edges)}"))

        self._view.update_page()


    # Legge e controlla l'ID del gene inserito. Restituisce il gene, oppure None dopo aver mostrato l'errore
    def _leggiGene(self):
        if self._model._grafo is None:
            self._view.alert("Devi prima creare il grafo!")
            return None

        id_gene = self._view._txtGeneId.value.strip().upper()
        if id_gene == "":
            self._view.alert("Devi inserire l'ID di un gene!")
            return None

        if id_gene not in self._model._dizionario_geni:
            self._view.alert("Devi inserire un ID valido!")
            return None

        return self._model._dizionario_geni[id_gene]


    def handleRicercaCammino(self, e):
        gene_sorgente = self._leggiGene()
        if gene_sorgente is None:
            return

        try:
            soglia = float(self._view._txtSoglia.value.strip().replace(",", "."))
        except ValueError:
            self._view.alert("Inserire una soglia numerica!")
            return
        if not 0.7 <= soglia <= 1:
            self._view.alert("La soglia deve essere compresa tra 0.7 e 1!")
            return

        risultato = self._model.ricerca_cammino(gene_sorgente, soglia)
        if risultato is None:
            self._view.alert("Esercizio 2 da implementare!")
            return
        cammino, costo = risultato

        self._view._lst_result.controls.clear()
        self._view._lst_result.controls.append(ft.Text(f"Costo massimo: {costo:.6f}"))
        self._view._lst_result.controls.append(ft.Text("Cammino: " + " → ".join(g.id_gene for g in cammino)))
        self._view.update_page()

