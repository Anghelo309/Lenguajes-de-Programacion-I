/*
Una empresa requiere un módulo de autenticación y cálculo de bonificaciones. 
Diseña un programa que pida el sueldo base y los años de antigüedad de un empleado.
• Si la antigüedad es mayor o igual a 10 años, recibe un bono del 15% sobre su sueldo.
• Si está entre 5 y 9 años, el bono es del 10%.
• Si está entre 1 y 4 años, el bono es del 5%.
• Si tiene menos de 1 año, no recibe bono.
Requerimiento: Muestra el sueldo base, el monto del bono asignado y el sueldo neto a cobrar utilizando estructuras selectivas (if-else o switch).
*/
#include<iostream>
using namespace std;
int antiguedad;
float sueldoBase;
void autenticacion(float &sueldoBase,int &antiguedad);
void bonificaciones(float sueldoBase,int antiguedad);
int main() {
	cout << "\n Sistema de autenticacion y calculo de bonificaciones\n"<<endl;
	autenticacion(sueldoBase,antiguedad);
	bonificaciones(sueldoBase,antiguedad);
}
void autenticacion(float &sueldoBase, int &antiguedad) {
	do {
		cout <<"\n Ingrese su sueldo base : ";cin >> sueldoBase;
		if(sueldoBase<=0)
			cout << "\n ERROR: El sueldo ingresado no puede ser menor que cero \n";
	}while(sueldoBase<=0);
	
	do {
		cout << "\n Ingrese los años de antiguedad trabajados en la empresa: "; cin >> antiguedad;
		if(antiguedad<0)
			cout << "\n ERROR: Los años de antiguedad ingresados no pueden ser negativos \n";
	}while(antiguedad<0);
	
}
void bonificaciones(float sueldoBase, int antiguedad) {
	float bono,sueldoFinal;
	if(antiguedad>=10) 
		bono = sueldoBase*0.15;
	else if (antiguedad>=5)
		bono = sueldoBase*0.10;
	else if (antiguedad>=1)
		bono = sueldoBase*0.05;
	else 
		bono = 0;
	sueldoFinal= sueldoBase+bono;
	cout << "\n=== BOLETA DE PAGO ===\n";
    cout << " Sueldo base:\tS/ " << sueldoBase << "\n";
    cout << " Bono :\tS/ "<< bono << "\n";
    cout << " Sueldo neto:\tS/ "<< sueldoFinal << "\n";

}