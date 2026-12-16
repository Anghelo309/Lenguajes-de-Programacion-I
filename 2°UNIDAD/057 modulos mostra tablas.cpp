#include<iostream>
using namespace std;
//variable global
int n;
//protoptipo de la funcion
void mostrarTabla(int);

int main(){
	cout << "Ingrese un numeo (1 al 9): ";
	cin >>n;
	cout <<"\nTabla de multiplicar del "<< n << "\n";
	mostrarTabla(n);
	return 0;
}
//Funcion que muestra la tabla de multiplicar
void mostrarTabla(int n) {
	int i; //variable local
	for (i = 1; i <= 10; i++) {
		cout << n << " x " << i << " = " << n * i << endl;
	}
}