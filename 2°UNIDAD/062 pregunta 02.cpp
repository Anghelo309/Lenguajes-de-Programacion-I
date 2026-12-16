/*
Escribe un programa que simule un cajero automático para realizar retiros de dinero.
• El usuario inicia con un saldo de S/ 2,000.
• Mediante un menú interactivo (do-while), el usuario podrá elegir entre: [1] Consultar saldo, [2] Retirar dinero, [3] Salir.
• En la opción de retiro, valida que el monto solicitado no sea mayor al saldo disponible ni sea menor o igual a 0.
Requerimiento: El bucle debe repetirse continuamente hasta que el usuario elija la opción [3] Salir.
*/

#include <iostream>
using namespace std;

int main() {
    double saldo=2000, monto;
    int opcion;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
        cout << "\n===== CAJERO AUTOMATICO =====\n";
        cout << "[1] Consultar saldo\n";
        cout << "[2] Retirar dinero\n";
        cout << "[3] Salir\n";
        cout << "Elija una opcion: "; cin >> opcion;

        switch(opcion) {
            case 1:
                cout << "Saldo disponible: S/ " << saldo << "\n";
                break;

            case 2:
                cout << "Monto a retirar: S/ "; cin >> monto;
                if(monto<=0)
                    cout << "Error: el monto debe ser mayor a 0.\n";
                else if(monto>saldo)
                    cout << "Error: el monto supera el saldo disponible.\n";
                else {
                    saldo-=monto;
                    cout << "Retiro exitoso. Nuevo saldo: S/ " << saldo << "\n";
                }
                break;
                
            case 3:
                cout << "Gracias por usar el cajero. Hasta pronto.\n";
                break;
                
            default:
                cout << "Opcion invalida. Intente nuevamente.\n";
        }
    } while(opcion!=3);

    return 0;
}
