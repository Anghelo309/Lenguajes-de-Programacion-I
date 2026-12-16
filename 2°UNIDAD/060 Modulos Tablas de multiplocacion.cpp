#include<iostream>
using namespace std;
int tablaMultiplicacion(int n);
int main() {
	cout << "La tabla de multiplicacion del 1 al 10 es: "<<endl;
	int total=tablaMultiplicacion(10);
	
	return 0;
}
int tablaMultiplicacion(int n) {
	for(int i=1;i<=n; i++)
		cout<< i <<" x " << "10" << " = "<< i*10 <<endl;
 return 1;
}