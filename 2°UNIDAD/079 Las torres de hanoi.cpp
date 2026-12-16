/*
La empresa de logistica "Altiplano Cargo" de Juliaca debe trasladar una pila de
contenedores de distinto tamano desde el muelle A hasta el muelle C, usando el
muelle B como zona temporal. El operario de la grua solo puede mover un
contenedor a la vez y nunca puede colocar un contenedor grande sobre uno mas
pequeno. El supervisor necesita la lista ordenada de movimientos y el total.

Entradas:
    - Cantidad de contenedores (n), entero positivo.
    - Opcion para repetir el calculo (s/n).

Salidas:
    - Tabla con el numero de movimiento, el contenedor movido, el muelle de
      origen y el muelle de destino.
    - Total de movimientos realizados.
*/

#include <iostream>

using namespace std;

int contador=0;

void hanoi(int n,char origen,char destino,char auxiliar) {
    if(n==1) {
        contador++;
        cout<<contador<<"\t"<<n<<"\t"<<origen<<"\t"<<destino<<endl;
        return;
    }

    hanoi(n-1,origen,auxiliar,destino);

    contador++;
    cout<<contador<<"\t"<<n<<"\t"<<origen<<"\t"<<destino<<endl;

    hanoi(n-1,auxiliar,destino,origen);
}

int main() {
    int n;
    char opcion;

    do {
        do {
            cout<<"Ingrese la cantidad de contenedores: ";
            cin>>n;

            if(n<=0)
                cout<<"Error: debe ser un numero positivo."<<endl;

        } while(n<=0);

        contador=0;

        cout<<endl;
        cout<<"Mov\tContenedor\tOrigen\tDestino"<<endl;

        hanoi(n,'A','C','B');

        cout<<endl;
        cout<<"Total de movimientos: "<<contador<<endl;

        cout<<endl;
        cout<<"Desea calcular otro caso (s/n): ";
        cin>>opcion;
        cout<<endl;

    } while(opcion=='s' || opcion=='S');

    return 0;
}