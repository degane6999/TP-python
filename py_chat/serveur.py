import socket
import threading
from datetime import datetime

HOTE = "127.0.0.1"
PORT = 6000
MENU = "1 : écrire un message   2 : voir la conversation >"

conversation = []
verrou = threading.Lock()


def ajouter(ligne):
    with verrou:
        conversation.append(ligne)
    print(ligne)


def envoyer(fichier, ligne):
    fichier.write(ligne + "\n")
    fichier.flush()


def recevoir(fichier):
    ligne = fichier.readline()
    if ligne == "":
        raise ConnectionError
    return ligne.rstrip("\r\n")


def demander_pseudo(fichier):
    while True:
        envoyer(fichier, "Choisissez un pseudo >")
        pseudo = recevoir(fichier).strip()
        if pseudo != "":
            return pseudo
        envoyer(fichier, "Pseudo invalide.")


def gerer_client(sock):
    fichier = sock.makefile("rw", encoding="utf-8")
    pseudo = None
    try:
        pseudo = demander_pseudo(fichier)
        envoyer(fichier, f"Bienvenue {pseudo} !")
        ajouter(f"*** {pseudo} s'est connecté(e)")

        while True:
            envoyer(fichier, MENU)
            choix = recevoir(fichier).strip()

            if choix == "1":
                envoyer(fichier, "Votre message >")
                message = recevoir(fichier).rstrip("> ")
                if message.strip() == "":
                    envoyer(fichier, "Message vide.")
                else:
                    heure = datetime.now().strftime("%H:%M")
                    ajouter(f"[{heure}] {pseudo} : {message}")
                    envoyer(fichier, "Message envoyé.")

            elif choix == "2":
                envoyer(fichier, "--- conversation ---")
                with verrou:
                    copie = list(conversation)
                if copie:
                    for ligne in copie:
                        envoyer(fichier, ligne)
                else:
                    envoyer(fichier, "(vide)")
                envoyer(fichier, "--- fin ---")

            else:
                envoyer(fichier, "Choix invalide.")

    except (ConnectionError, OSError):
        pass
    finally:
        if pseudo is not None:
            ajouter(f"*** {pseudo} s'est déconnecté(e)")
        try:
            fichier.close()
            sock.close()
        except OSError:
            pass


def main():
    serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serveur.bind((HOTE, PORT))
    serveur.listen()
    print(f"Serveur en écoute sur {HOTE}:{PORT}")

    try:
        while True:
            sock, adresse = serveur.accept()
            thread = threading.Thread(target=gerer_client, args=(sock,), daemon=True)
            thread.start()
    except KeyboardInterrupt:
        print("\nArrêt du serveur.")
    finally:
        serveur.close()


if __name__ == "__main__":
    main()