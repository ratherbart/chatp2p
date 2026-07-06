import socket
import threading
import argparse
import sys
import readline

BUFFER_SIZE = 1024

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(BUFFER_SIZE).decode()

            if not message:
                break

            # Aktualnie wpisywany tekst
            current = readline.get_line_buffer()

            # Powrót na początek linii
            print("\r", end="")

            # Wyświetlenie wiadomości
            print(message)

            # Ponowne wyświetlenie prompta i wpisanego tekstu
            print("> " + current, end="", flush=True)

        except:
            break

    print("\nPołączenie zostało zamknięte.")

def send_messages(sock, username):
    """Wysyła wiadomości."""
    while True:
        try:
            msg = input("> ")

            if msg.lower() in ["exit", "quit"]:
                print("Zamykanie...")
                sock.shutdown(socket.SHUT_RDWR)
                sock.close()
                break

            sock.send(f"{username}: {msg}".encode())

        except:
            break


def server_mode(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", port))
    server.listen(1)

    print(f"Oczekiwanie na połączenie na porcie {port}...")

    conn, addr = server.accept()

    print(f"Połączono z {addr}")

    return conn


def client_mode(ip, port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    print("Łączenie...")

    client.connect((ip, port))

    print("Połączono.")

    return client


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--listen", type=int,
                        help="Port do nasłuchiwania")

    parser.add_argument("--connect", nargs=2,
                        metavar=("IP", "PORT"),
                        help="Połącz z hostem")

    parser.add_argument("--name", required=True,
                        help="Nazwa użytkownika")

    args = parser.parse_args()

    if args.listen:
        sock = server_mode(args.listen)

    elif args.connect:
        ip = args.connect[0]
        port = int(args.connect[1])

        sock = client_mode(ip, port)

    else:
        parser.print_help()
        return

    threading.Thread(target=receive_messages,
                     args=(sock,),
                     daemon=True).start()

    send_messages(sock, args.name)
 

if __name__ == "__main__":
    main()
