#include <iostream>
#include <cstring>
using namespace std;

int main () {
	char nombre[30];
	char apellido_paterno[30];
	char apellido_materno[30];
	char nota[30]="20";
	char completo[60];
	 int edad;
	
	cout << "Nombre: ";
	cin.getline(nombre, 30);                 // lee hasta 29 caracteres + '\0'
	cout << "Apellido Paterno: ";
	cin.getline(apellido_paterno, 30);
	cout << "Apellido Materno: ";
	cin.getline(apellido_materno, 30);
	cout << "Edad :";
	cin >>edad;
	cout <<"Ingrese tu nota :";
	cin >>nota;
	cout << "Tu nombre tiene " << strlen(nombre) << " letras" << endl;
	
	
	strcpy(completo, nombre);                // completo = nombre
	strcat(completo, " ");                   // completo = completo + " "
	strcat(completo, apellido_paterno);              // completo = completo + apellido
	strcat(completo, " ");  
	strcat(completo, apellido_materno);  
	cout << "Nombre: \t" <<"Apellido Paterno: \t"<<"Apellido Materno: \t"<<"Edad: \t"<<"Nota: \t"<< endl<<nombre<<"\t""\t"<<apellido_paterno<<"\t""\t"<<apellido_materno<<"\t""\t""\t"<<edad<<"\t"<<nota<<"\t"<< endl;
	
	if (strcmp(nombre, "Angel") == 0){
		cout << "Hola, Angel! Tu nota es: " << nota <<  endl;
		cout << "Edad: "<<edad<<endl;
		cout << "Nota: "<<nota<<endl;
	}
	else
		cout << "No eres Angel" << endl;
	return 0;
}