import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        #leggo il valore inserito nel TextField della View
        valore_inserito=self._view.importo_medio_minimo.value

        if valore_inserito is None or valore_inserito.strip()=="":
            self._view.show_alert("Inserire un valore numerico in euro come soglia")
            return

        try:
            soglia=float(valore_inserito.strip())
            if soglia < 0:
                self._view.show_alert("Inserire un valore positivo o pari a 0")
                return

        except ValueError:
            self._view.show_alert("Valore non valido. Inserire un numero")
            return


        #costruisco il grafo nel Model filtrando gli archi con peso >= soglia
        self._model.costruisci_grafo(soglia)

        #pulisco e popolo la ListView della View
        self._view.lista_visualizzazione.controls.clear()

        num_nodi= self._model.get_num_nodes()
        num_archi= self._model.get_num_edges()
        edges= self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali (nodi): {num_nodi}", weight=ft.FontWeight.BOLD)
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti (archi): {num_archi}", weight=ft.FontWeight.BOLD)
        )
        self._view.lista_visualizzazione.controls.append(ft.Divider())

        if not edges:
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"Nessun collegamento trovato con importo medio >= {soglia:.2f} €.")
            )
        else:
            for u, v, data in edges:
                peso = data["weight"]
                self._view.lista_visualizzazione.controls.append(
                    ft.Text(f"{u} <-> {v} | Importo medio: {peso:.2f} €")
                )

        #aggiorno la pagina grafica
        self._view.update()



