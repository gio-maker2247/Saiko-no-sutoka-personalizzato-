import random
import time

# SAIKO — NOTTE A KISARAGI
# Gioco horror testuale originale, costruito a partire dalle modalità dell'autore.
# Avvio: python main.py

NOME_GIOCO = "SAIKO — NOTTE A KISARAGI"
VERSIONE = "0.2.0"


def pausa():
    input("\nPremi INVIO per continuare...")


def scegli(testo, opzioni):
    """Legge una scelta valida. opzioni è un iterabile di stringhe."""
    valide = {str(x) for x in opzioni}
    while True:
        risposta = input(testo).strip().lower()
        if risposta in valide:
            return risposta
        print("Scelta non valida. Riprova.")


def barra(titolo, valore, massimo, larghezza=20):
    valore = max(0, min(massimo, valore))
    pieni = int(larghezza * valore / massimo)
    return f"{titolo}: [{'#' * pieni}{'-' * (larghezza - pieni)}] {valore}/{massimo}"


def intestazione(modalita):
    print("\n" + "=" * 58)
    print(f"  {NOME_GIOCO}  |  {modalita.upper()}")
    print("=" * 58)


def modalita_rivality(difficolta="normale"):
    chiavi = 0
    pagine = 0
    accendino = False
    vita = 200
    visibilita = 50
    ko = 0
    vinto = False
    finale = ""
    danno = {"facile": 45, "normale": 60, "incubo": 75}.get(difficolta, 60)

    intestazione("Rivality")
    print("Trova una via d'uscita dalla scuola. Saiko è sulle tue tracce.")
    while vita > 0 and not vinto:
        print("\n" + "-" * 48)
        print(f"Chiavi {chiavi}/3 | Pagine {pagine}/8 | Accendino: {'sì' if accendino else 'no'}")
        print(barra("Vita Akira", vita, 200))
        print(f"Visibilità: {visibilita}%")
        if ko:
            print(f"Saiko è KO: ancora {ko} turni.")
            ko -= 1
        else:
            print("Senti dei passi veloci nel corridoio...")
        print("\n1 - Cerca oggetti\n2 - Combatti\n3 - Tenta la fuga\n0 - Torna al menu")
        scelta = scegli("> ", ["0", "1", "2", "3"])
        if scelta == "0":
            return
        if scelta == "1":
            visibilita = min(100, visibilita + 10)
            rischio = min(.9, .60 + visibilita / 300)
            if ko == 0 and random.random() < rischio:
                print("\nJUMP SCARE! Saiko ti sorprende!")
                input("Premi INVIO per reagire...")
                if random.random() < .5:
                    print("Schivi e contrattacchi: Saiko cade a terra!")
                    vita = min(200, vita + 30)
                    ko = 3
                else:
                    print("L'attacco ti colpisce.")
                    vita -= danno
            else:
                r = random.random()
                if r < .25 and not accendino:
                    accendino = True
                    print("Hai trovato un accendino.")
                elif r < .50 and pagine < 8:
                    pagine += 1
                    print(f"Hai trovato una pagina. ({pagine}/8)")
                elif r < .78 and chiavi < 3:
                    risposta = input("Enigma: quanto fa 4 + 3 * 2? ").strip()
                    if risposta == "10":
                        chiavi += 1
                        print("Risposta corretta: hai trovato una chiave!")
                    else:
                        print("Enigma fallito.")
                else:
                    print("Non trovi nulla di utile.")
        elif scelta == "2":
            if ko > 0:
                print("Saiko è già a terra. Approfittane per esplorare.")
            else:
                print("Saiko ti blocca il passaggio. Premi INVIO per tentare un contrattacco.")
                input()
                if random.random() < .5:
                    print("Colpo riuscito! Saiko è KO.")
                    vita = min(200, vita + 40)
                    visibilita = max(0, visibilita - 20)
                    ko = 3
                else:
                    print("Saiko anticipa la tua mossa!")
                    vita -= 70 if difficolta == "incubo" else 55
        elif scelta == "3":
            print("\n1 - Porta con tre chiavi\n2 - Brucia le pagine\n3 - Prova a convincere Saiko a lasciarti andare")
            metodo = scegli("> ", ["1", "2", "3"])
            if metodo == "1" and chiavi >= 3:
                vinto, finale = True, "FUGA CON LE CHIAVI"
            elif metodo == "2" and accendino and pagine >= 8:
                vinto, finale = True, "IL SEGRETO BRUCIATO"
            elif metodo == "3":
                if scegli("Vuoi provare a fidarti di Saiko? (si/no): ", ["si", "no"]) == "si":
                    if random.random() < .35:
                        vinto, finale = True, "PACE IMPREVISTA"
                    else:
                        print("Saiko non è pronta a lasciarti andare.")
                        vita -= 35
            else:
                print("Non hai ancora gli oggetti necessari.")
    print("\n" + (f"VITTORIA — {finale}" if vinto else "GAME OVER — Akira non è riuscito a fuggire."))
    pausa()


def modalita_tsundere(difficolta="normale"):
    vita = 200
    vita_kimi = 100
    sopravvivenza = 0
    affetto = 50
    nascondino = False
    timer = 200
    vinto = False
    intestazione("Tsundere")
    print("Proteggi Kimi, gestisci il rapporto con Saiko e trova il momento giusto per fuggire.")
    while vita > 0 and vita_kimi > 0 and not vinto:
        print("\n" + "-" * 48)
        print(barra("Akira", vita, 200), "|", barra("Kimi", vita_kimi, 100))
        print(f"Affetto di Saiko: {max(0, min(100, affetto))}% | Tempo protetto: {sopravvivenza}/300")
        if nascondino:
            print(f"NASCONDINO — tempo rimasto: {timer}")
            if scegli("Digita 'cerca' per cercare Saiko, oppure 'aspetta': ", ["cerca", "aspetta"]) == "cerca":
                if random.random() < .6:
                    print("L'hai trovata! Saiko si calma e il gioco finisce.")
                    nascondino = False
                    timer = 200
                    affetto = min(100, affetto + 20)
                else:
                    print("Non era qui.")
                    timer -= 40
            else:
                timer -= 30
            if timer <= 0:
                print("Non sei riuscito a trovarla in tempo.")
                vita = 0
            continue
        print("\n1 - Esplora con Saiko\n2 - Proteggi Kimi\n3 - Gioca a nascondino\n4 - Fuga finale\n0 - Menu")
        scelta = scegli("> ", ["0", "1", "2", "3", "4"])
        if scelta == "0":
            return
        if scelta == "1":
            print("Attraversi il corridoio insieme a Saiko.")
            if random.random() < .35:
                tasto = random.choice(["W", "A", "S", "D"])
                mossa = input(f"Per evitare l'ostacolo premi {tasto}: ").strip().upper()
                if mossa != tasto:
                    print("Non hai reagito in tempo!")
                    vita -= 55
                else:
                    print("Schivata perfetta.")
            else:
                print("Il momento tranquillo migliora il vostro rapporto.")
                affetto = min(100, affetto + 12)
            sopravvivenza += 30
        elif scelta == "2":
            azione = scegli("Premi S per fare da scudo o D per deviare: ", ["s", "d"])
            if azione in ("s", "d"):
                print("Kimi è al sicuro. Saiko nota il tuo coraggio.")
                affetto = min(100, affetto + 8)
            sopravvivenza += 45
        elif scelta == "3":
            print("Saiko scompare tra le aule. Devi trovarla prima che scada il tempo.")
            nascondino, timer = True, 200
        elif scelta == "4":
            if sopravvivenza >= 300 and vita_kimi > 0:
                vinto = True
            else:
                print("Per fuggire devi proteggere Kimi per altri", 300 - sopravvivenza, "secondi.")
    print("\n" + ("VITTORIA — FUGA INSIEME" if vinto else "GAME OVER — Non siete riusciti a salvarvi."))
    pausa()


def modalita_stalker(difficolta="normale"):
    notte = 1
    fase = 0
    fasi = ["Mattina", "Pomeriggio", "Tramonto", "Sera", "Notte"]
    tensione = 0
    vinto = False
    perso = False
    soglia = 85 if difficolta == "incubo" else 100
    intestazione("Stalker")
    print("Resisti per tre notti. Le tue scelte influenzano la tensione di chi ti osserva.")
    while notte <= 3 and not perso:
        print(f"\nNOTTE {notte}/3 | {fasi[fase]} | Tensione: {tensione}%")
        print("1 - Segui la routine scolastica\n2 - Parla con una studentessa\n3 - Avanza il tempo\n0 - Menu")
        scelta = scegli("> ", ["0", "1", "2", "3"])
        if scelta == "0":
            return
        if scelta == "1":
            print("La giornata procede senza incidenti.")
            tensione = max(0, tensione - 5)
        elif scelta == "2":
            print("Una studentessa ti saluta nel corridoio.")
            if scegli("Ricambi il saluto? (si/no): ", ["si", "no"]) == "si":
                if random.random() < .5:
                    print("Scambiate qualche parola. Qualcuno vi osserva da lontano...")
                    tensione += 20
                else:
                    print("La studentessa prosegue per la sua strada.")
            else:
                print("Eviti la conversazione.")
                tensione = max(0, tensione - 3)
        elif scelta == "3":
            fase += 1
            if fase == len(fasi):
                print(f"Hai superato la notte {notte}.")
                notte += 1
                fase = 0
                tensione = max(0, tensione - 20)
                if notte > 3:
                    vinto = True
        if tensione >= soglia:
            print("La tensione è esplosa: qualcuno ti ha trovato.")
            perso = True
    print("\n" + ("VITTORIA — TRE NOTTI SUPERATE" if vinto else "GAME OVER — STALKER"))
    pausa()


def modalita_halloween(difficolta="normale"):
    vita = 100
    zucche = 0
    obiettivo = 90
    cicatrici = 0
    costume = False
    yui_trappola = True
    scheletro = 0
    rallentato = 0
    svenuto = 0
    intestazione("Halloween — Lotta e prese")
    print("Raccogli 90 zucche nella scuola infestata. Attenzione a Yui e allo scheletro arancione.")
    while vita > 0 and zucche < obiettivo:
        print("\n" + "-" * 52)
        print(barra("Vita Akira", vita, 100))
        print(f"Zucche: {zucche}/{obiettivo} | Cicatrici: {cicatrici} | Costume: {'sì' if costume else 'no'}")
        if svenuto > 0:
            print(f"Sei svenuto. Turni rimanenti: {svenuto}")
            svenuto -= 1
            if svenuto == 0:
                danno = random.choice([35, 55])
                print(f"Ti risvegli, ma perdi {danno} punti vita.")
                vita -= danno
            continue
        print("\n1 - Esplora i corridoi\n2 - Controlla gli armadietti\n3 - Affronta Saiko\n4 - Liberati dallo scheletro (se ti blocca)\n0 - Menu")
        scelta = scegli("> ", ["0", "1", "2", "3", "4"])
        if scelta == "0":
            return
        if rallentato > 0:
            rallentato -= 1
        if scelta == "1":
            if random.random() < .35 and scheletro == 0:
                print("Uno scheletro arancione ti sorprende! Sei rallentato.")
                scheletro = 3
            else:
                r = random.random()
                if r < .4:
                    trovate = random.randint(1, 5)
                    zucche = min(obiettivo, zucche + trovate)
                    print(f"Hai raccolto {trovate} zucche.")
                elif not costume and r < .58:
                    costume = True
                    print("Hai trovato un costume da zucca.")
                else:
                    print("Trovi solo ragnatele e banchi rovesciati.")
        elif scelta == "2":
            if yui_trappola:
                print("Una voce chiede aiuto dall'interno dell'armadietto...")
                if scegli("Apri l'armadietto? (si/no): ", ["si", "no"]) == "si":
                    print("Era una trappola! Yui ti assale.")
                    cicatrici += 1
                    vita -= 20
                else:
                    print("Ti allontani senza aprirlo.")
                yui_trappola = False
            else:
                print("L'armadietto è vuoto.")
        elif scelta == "3":
            print("\n1 - Calcio per creare distanza\n2 - Spinta per liberarti\n3 - Pugno rapido\n4 - Schivata\n5 - Contrattacco")
            mossa = scegli("> ", ["1", "2", "3", "4", "5"])
            successo = random.random() < (.6 if difficolta == "facile" else .45 if difficolta == "incubo" else .5)
            if successo:
                print("La manovra riesce: Saiko arretra e puoi riprendere fiato.")
                if mossa == "1":
                    zucche = min(obiettivo, zucche + 2)
                vita = min(100, vita + 5)
            else:
                danno = 30 if difficolta == "incubo" else 20
                print(f"Saiko anticipa la mossa. Perdi {danno} punti vita.")
                vita -= danno
                if mossa in ("2", "4") and random.random() < .25:
                    print("La presa ti lascia stordito per qualche turno.")
                    rallentato = 2
        elif scelta == "4":
            if scheletro > 0:
                if random.random() < .6:
                    print("Riesci a liberarti dallo scheletro!")
                    scheletro = 0
                else:
                    print("Lo scheletro resiste. Perdi 10 punti vita.")
                    vita -= 10
            else:
                print("Non sei bloccato da nessuno scheletro.")
        if not yui_trappola and random.random() < .18:
            print("Yui appare all'improvviso dal fondo del corridoio!")
            if cicatrici > 0 and random.random() < .25:
                print("Il colpo alla ferita ti mette fuori combattimento.")
                vita = 0
            else:
                print("Schivi per un soffio, ma resti ferito.")
                vita -= 10
                cicatrici += 1
    print("\n" + ("VITTORIA! Hai raccolto tutte le zucche e spezzato la maledizione." if vita > 0 else "GAME OVER — L'incubo di Halloween ti ha sconfitto."))
    pausa()


def menu_impostazioni(impostazioni):
    while True:
        intestazione("Impostazioni")
        print(f"1 - Difficoltà: {impostazioni['difficolta'].capitalize()}")
        print(f"2 - Testo lento: {'sì' if impostazioni['testo_lento'] else 'no'}")
        print("0 - Indietro")
        scelta = scegli("> ", ["0", "1", "2"])
        if scelta == "0":
            return
        if scelta == "1":
            print("1 - Facile\n2 - Normale\n3 - Incubo")
            d = scegli("> ", ["1", "2", "3"])
            impostazioni["difficolta"] = {"1": "facile", "2": "normale", "3": "incubo"}[d]
        elif scelta == "2":
            impostazioni["testo_lento"] = not impostazioni["testo_lento"]


def menu_principale():
    impostazioni = {"difficolta": "normale", "testo_lento": False}
    while True:
        intestazione("Menu principale")
        print("1 - Modalità Rivality")
        print("2 - Modalità Tsundere")
        print("3 - Modalità Stalker")
        print("4 - Modalità Halloween")
        print("5 - Impostazioni")
        print("6 - Come si gioca")
        print("0 - Esci")
        scelta = scegli("\nSeleziona una modalità: ", ["0", "1", "2", "3", "4", "5", "6"])
        if scelta == "0":
            print("Grazie per aver giocato. A presto!")
            break
        elif scelta == "5":
            menu_impostazioni(impostazioni)
        elif scelta == "6":
            intestazione("Come si gioca")
            print("Ogni modalità ha obiettivi e regole differenti.")
            print("- Rivality: raccogli chiavi o pagine per sbloccare una fuga.")
            print("- Tsundere: proteggi Kimi e sopravvivi abbastanza a lungo.")
            print("- Stalker: gestisci la tensione e supera tre notti.")
            print("- Halloween: raccogli 90 zucche evitando le trappole.")
            print("\nLe scelte sono numeriche. Puoi tornare al menu con 0 quando disponibile.")
            pausa()
        else:
            modalita = {
                "1": modalita_rivality,
                "2": modalita_tsundere,
                "3": modalita_stalker,
                "4": modalita_halloween,
            }[scelta]
            modalita(impostazioni["difficolta"])


if __name__ == "__main__":
    try:
        menu_principale()
    except (KeyboardInterrupt, EOFError):
        print("\nGioco interrotto. Alla prossima!")
