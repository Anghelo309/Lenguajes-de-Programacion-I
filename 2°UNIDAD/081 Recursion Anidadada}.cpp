/*
En la universidad, cada codigo de alumno tiene un numero de la suerte.
Se obtiene sumando los digitos del codigo; si el resultado tiene mas de un
digito, se vuelve a sumar, hasta que quede un solo digito.

Entradas:
    codigo : codigo del alumno (entero positivo)

Salidas:
    Numero de la suerte del alumno (un solo digito)
*/

#include <iostream>

using namespace std;

int S(int n) {
    if(n<10)
        return n;

    return S(S(n/10)+n%10);
}

int main() {
    int codigo;
    char op;

    do {
        do {
            cout<<"Ingrese el codigo del alumno: ";
            cin>>codigo;
        } while(codigo<0);

        cout<<"\nCodigo\t\tNumero de la suerte\n";
        cout<<codigo<<"\t\t"<<S(codigo)<<"\n";

        cout<<"\nDesea continuar? (s/n): ";
        cin>>op;
        cout<<"\n";
    } while(op=='s' || op=='S');

    return 0;
}0