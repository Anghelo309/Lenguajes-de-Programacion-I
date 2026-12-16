#include <iostream>
using namespace std;

const int N = 5;

int main() {
    int A[N];
    int i, j, min, aux;
    char opcion;

    do {
        cout<<"ORDENACION POR SELECCION\n\n";

        for(i=0; i<N; i++) {
            cout<<"Ingrese el numero "<<i+1<<": ";
            cin>>A[i];
        }

        cout<<"\nArreglo original:\n";

        for(i=0; i<N; i++)
            cout<<A[i]<<"\t";

        cout<<"\n\n";

        cout<<"Pasada\tMin(pos)\tIntercambio\t\tArreglo\n";

        for(i=0; i<N-1; i++) {
            min = i;

            for(j=i+1; j<N; j++)
                if(A[j] < A[min])
                    min = j;

            if(min != i) {
                aux = A[i];
                A[i] = A[min];
                A[min] = aux;
            }

            cout<<i+1<<"\t"<<min<<"\t\t";

            if(min != i)
                cout<<"A["<<i<<"] <-> A["<<min<<"]\t\t";
            else
                cout<<"ninguno\t\t\t";

            for(j=0; j<N; j++)
                cout<<A[j]<<" ";

            cout<<"\n";
        }

        cout<<"\nArreglo ordenado:\n";

        for(i=0; i<N; i++)
            cout<<A[i]<<"\t";

        cout<<"\n\nDesea ordenar otra lista? (s/n): ";
        cin>>opcion;
        cout<<"\n";

    } while(opcion=='s' || opcion=='S');

    return 0;
}