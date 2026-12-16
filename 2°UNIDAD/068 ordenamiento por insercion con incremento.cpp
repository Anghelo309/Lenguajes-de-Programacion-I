#include<iostream>
using namespace std;

const int N=5;

void mostrarArreglo(int numeros[]);
void ordenarShell(int numeros[]);

int main() {
    int numeros[N]={64,25,12,22,11};

    cout<<"Numero = ";
    mostrarArreglo(numeros);
    cout<<"\n";

    cout<<"Prueba de escritorio:\n";
    ordenarShell(numeros);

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

void ordenarShell(int numeros[]) {
    int clave,j,pasada=1;

    for(int inc=N/2;inc>=1;inc/=2) {
        cout<<"\nINCREMENTO = "<<inc<<"\n";

        for(int i=inc;i<N;i++) {
            clave=numeros[i];
            j=i-inc;

            cout<<"\nPasada "<<pasada<<": (i="<<i<<") clave="<<clave<<"\n";

            while(j>=0) {
                cout<<"\tj="<<j<<":\t"<<numeros[j]<<">"<<clave<<"?\t";

                if(numeros[j]>clave) {
                    numeros[j+inc]=numeros[j];
                    cout<<"Si, desplazo\t";
                    mostrarArreglo(numeros);
                    cout<<"\n";

                    j-=inc;
                }
                else {
                    cout<<"No\n";
                    break;
                }
            }

            numeros[j+inc]=clave;

            cout<<"\tInsertar "<<clave<<" en la posicion "<<j+inc<<"\n";
            cout<<"\tResultado: ";
            mostrarArreglo(numeros);
            cout<<"\n";

            pasada++;
        }

        cout<<"\nResultado con incremento "<<inc<<": ";
        mostrarArreglo(numeros);
        cout<<"\n";
    }
}