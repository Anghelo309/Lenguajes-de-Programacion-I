#include <iostream>
using namespace std;
int main() {
    int n,m,i,j,suma=0, matriz[50][50];
    cout << "Ingrese numero de Filas (n): ";
    cin >> n;
    cout << "Ingrese numero de Columnas (m): ";
    cin >> m;
    for(i=0;i<n;i++)
    	for (j=0;j<m;j++){
            cout << "Elemento [" << i << "][" << j << "]: ";
            cin >> matriz[i][j];
            suma += matriz[i][j];

	}
	cout << "\nMatriz:\n";
	for(i=0;i<n;i++){
    	for(j=0;j<m;j++)
        cout << matriz[i][j] << "\t";
    cout << endl;}
	cout<<"La suma de todos los elementos: "<<suma<< endl;
	return 0;
  }