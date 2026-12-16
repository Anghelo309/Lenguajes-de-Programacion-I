#include<iostream>
using namespace std;
//variables globales
int a,b;
//protoptipos de las funciones
void suma(int,int);
void resta(int,int);
void multiplicacion(int,int);
void division(float,float);
int main() {
	cout << "\nSistema de modulos para operaciones basicas de dos numeros\n";
	cout << "\nIngresa el primer numero : "<< endl; cin >> a;
	cout << "\nIngresa el segundo numero : "<< endl; cin >> b;
	cout << "Operaciones" << endl;
	suma(a,b);
	resta(a,b);
	multiplicacion(a,b);
	division(a,b);
	
	return 0;
}
//Funcion que muestra la suma de dos numeros
void suma(int a,int b) {
	cout << "\nSuma\n";
	cout << a << " + " << b << " = " << a + b <<endl;
}
//Funcion que muestra la resta de dos numeros
void resta(int a,int b) {
	cout << "\nResta\n";
	cout << a << " - " << b << " = " << a - b <<endl;
}
//Funcion que muestra la multiplicacion de dos numeros
void multiplicacion(int a,int b) {
	cout << "\nMultiplicacion\n";
	cout << a << " x " << b << " = " << a * b <<endl;
}
//Funcion que muestra la division de dos numeros
void division(float a,float b) {
	cout << "\nDivision\n";
	cout << a << " / " << b << " = " << a / b <<endl;
}
