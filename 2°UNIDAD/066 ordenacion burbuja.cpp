#include<iostream>
using namespace std;

const int N=5;

void leerDatos(int numeros[]);
void mostrarArreglo(int numeros[]);
void ordenarBurbuja(int numeros[]);

int main() {
    int numeros[N];

    leerDatos(numeros);

    cout<<"\nArreglo original: ";
    mostrarArreglo(numeros);
    cout<<"\n";

    ordenarBurbuja(numeros);

    cout<<"\nResultado final: ";
    mostrarArreglo(numeros);
    cout<<"\n";

    return 0;
}

void leerDatos(int numeros[]) {
    for(int i=0;i<N;i++) {
        cout<<"Numero "<<i+1<<": ";
        cin>>numeros[i];
    }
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

void ordenarBurbuja(int numeros[]) {
    int aux;

    for(int i=0;i<N-1;i++) {
        cout<<"\nPasada "<<i+1<<": (i="<<i<<") j varia de 0 a "<<N-2-i<<"\n";

        for(int j=0;j<N-1-i;j++) {
            cout<<"\tj="<<j<<":\t"<<numeros[j]<<">"<<numeros[j+1]<<"?\t";

            if(numeros[j]>numeros[j+1]) {
                aux=numeros[j];
                numeros[j]=numeros[j+1];
                numeros[j+1]=aux;

                cout<<"Si, intercambio\t";
            }
            else
                cout<<"No\t\t\t";

            mostrarArreglo(numeros);
            cout<<"\n";
        }

        cout<<"\tResultado: ";
        mostrarArreglo(numeros);
        cout<<"\n";
    }
}