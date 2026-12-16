#include<iostream>
using namespace std;

const int N=5;

void mostrarArreglo(int numeros[]);
void ordenarInsercion(int numeros[]);

int main() {
    int numeros[N]={64,25,12,22,11};

    cout<<"Numero = ";
    mostrarArreglo(numeros);
    cout<<"\n";

    cout<<"Prueba de escritorio:\n";
    ordenarInsercion(numeros);

    cout<<"\nResultado final: ";
    mostrarArreglo(numeros);
    cout<<"\n";

    return 0;
}

void mostrarArreglo(int numeros[]) {
    cout<<"[";

    for(int i=0;i<N;i++) {
        cout<<numeros[i];

        if(i<N-1)
            cout<<", ";
    }

    cout<<"]";
}

void ordenarInsercion(int numeros[]) {
    int clave,j;

    for(int i=1;i<N;i++) {
        clave=numeros[i];
        j=i-1;

        cout<<"\nPasada "<<i<<": (i="<<i<<") clave="<<clave<<"\n";

        while(j>=0) {
            cout<<"\tj="<<j<<":\t"<<numeros[j]<<">"<<clave<<"?\t";

            if(numeros[j]>clave) {
                numeros[j+1]=numeros[j];
                cout<<"Si, desplazo\t";
                mostrarArreglo(numeros);
                cout<<"\n";

                j--;
            }
            else {
                cout<<"No\n";
                break;
            }
        }

        numeros[j+1]=clave;

        cout<<"\tInsertar "<<clave<<" en la posicion "<<j+1<<"\n";
        cout<<"\tResultado: ";
        mostrarArreglo(numeros);
        cout<<"\n";
    }
}