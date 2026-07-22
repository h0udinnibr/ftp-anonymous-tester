from ftplib import FTP
from ftplib import error_perm
import ipaddress

# Receber um endereço IP ou hostname.
# Tentar conectar na porta 21.
# Verificar se o banner FTP aparece.
# Tentar login como anonymous.
# Informar:
# Login permitido
# Login negado
# Servidor indisponível

def menu():
    RED = "\033[31m"
    GREEN = "\033[32m"
    RESET = "\033[0m"
    print(RED + "  .:'                                  `:.")
    print(" ::'                                    `::")
    print(":: :.                                  .: ::")
    print(" `:. `:.             .             .:'  .:'")
    print("   `::. `::          !           ::' .::'")
    print("      `::.`::.    .' ! `.    .::'.::'")
    print("        `:.  `::::'':!:``::::'   ::'")
    print("        :'*:::.  .:' ! `:.  .:::*`:")
    print("       :: HHH::.   ` ! '   .::HHH ::")
    print("      ::: `H TH::.  `!'  .::HT H' :::")
    print("      ::..  `THHH:`:   :':HHHT'  ..::")
    print("      `::      `T: `. .' :T'      ::'")
    print("        `:. .   :          :   . .:'")
    print("          `::'               `::'")
    print("            :'  .`.  .  .'.  `:")
    print("            :' ::.       .:: `:")
    print("            :' `:::     :::' `:")
    print("             `.  ``     ''  .'")
    print("              :`...........':")
    print("              ` :`.     .': '")
    print("               `:  `...'  :'     \x1B[3mdeveloped by: h0udinni\x1B[0m" + RESET)
    print( GREEN + '+' + '-'*22 + '\x1B[3mFTP_ANONYMOUS_TESTER\x1B[0m' + GREEN + '-'*22 + '+'  + RESET)

def gethost():
    global host
    while True:
        try:
            host=str(input('Enter an IP Address (IPv4 format 255.255.255.255) (e,g: 127.0.0.1): '))
            ip=(ipaddress.ip_address(host))
            if bool(ip) == True:
                break
        except ValueError:
            print('Enter a valid IP.')

def ftp_test(host):
    try:
        print(f"Server: {host}")
        ftp = FTP(host, timeout=5)
        print("Banner:")
        print(ftp.getwelcome())
        ftp.login("anonymous", "test@email.com")
        print("Login anônimo permitido.")
        ftp.dir()
        ftp.quit()
    except error_perm:
        print("Login negado.")
    except TimeoutError:
        print("Servidor não respondeu.")
    except OSError:
        print("Não foi possível conectar.")

menu()
gethost()
ftp_test(host)