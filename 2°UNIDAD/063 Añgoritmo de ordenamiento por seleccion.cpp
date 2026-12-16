#include <iostream>
#include <vector>
using namespace std;

void selectionSort(vector<int>& arr) {
    int n=arr.size();
    int i, j, min, aux;

    for(i=0; i<n-1; i++) {
        min=i;

        for(j=i+1; j<n; j++)
            if(arr[j]<arr[min])
                min=j;

        aux=arr[i];
        arr[i]=arr[min];
        arr[min]=aux;
    }
}

int main() {
    int n, i;

    cout<<"Cantidad de datos: ";
    cin>>n;

    vector<int> datos(n);

    for(i=0; i<n; i++) {
        cout<<"Dato "<<i+1<<": ";
        cin>>datos[i];
    }

    selectionSort(datos);

    cout<<"\nPosicion\tValor\n";
    for(i=0; i<n; i++)
        cout<<i+1<<"\t\t"<<datos[i]<<"\n";

    return 0;
}