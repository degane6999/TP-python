import socket

HOTE = "127.0.0.1"
PORT = 6000


def main():
    try:
        sock = socket.create_connection((HOTE, PORT))
    except ConnectionRefusedError:
        print("Connexion refusée : le serveur n'est pas lancé.")
        return

    fichier = sock.makefile("rw", encoding="utf-8")
    try:
        while True:
            ligne = fichier.readline()
            if ligne == "":                    # le serveur a fermé la connexion
                print("Connexion fermée par le serveur.")
                break
            ligne = ligne.rstrip("\r\n")

            if ligne.endswith(">"):            # c'est une invite : on répond
                reponse = input(ligne + " ")
                fichier.write(reponse + "\n")
                fichier.flush()
            else:                              # ligne normale : on l'affiche
                print(ligne)

    except (KeyboardInterrupt, EOFError):      # Ctrl+C, Ctrl+D, Ctrl+Z + Entrée
        print()
    except OSError:
        print("Connexion perdue.")
    finally:
        try:
            fichier.close()
            sock.close()
        except OSError:
            pass


if __name__ == "__main__":
    main()