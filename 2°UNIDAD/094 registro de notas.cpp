#include<iostream>
#include<fstream>
#include<string>
#include<iomanip>
using namespace std;
int main(){
	ofstream salida("notas.txt");
	if (!salida){
		cout<<"No se puede crear archivo"<<endl;
		return 1;
	}
	//nombre, paterno, materno, edad, nota
	salida << "Angel Quispe Mamani 19 16"<<endl;
	salida << "Gustavo Flores Condori 20 14"<<endl;
	salida << "Maycol Huanca Ramos 18 15"<<endl;
	salida.close();
	//agregar un registro al final
	ofstream agregar("notas.txt",ios::app);
	agregar<<"Pepe Apaza Choque 21 13"<<endl;
	agregar.close();
	//leer el archivo registro por registro
	ifstream entrada("notas.txt");
	if (!entrada){
		cout<<"No se pudo abrir este archivo"<<endl;
		return 1;
	}
	string nombre, paterno, materno;
	int edad, nota;
	int orden = 0;
	string separador(53,'-');
	cout<<left<<setw(5)<<"Nro"<<setw(12)<<"Nombre"<<setw(12)<<"A.Paterno"<<setw(12)<<"A.Materno"<<setw(6)<<"Edad"<<setw(6)<<"Nota"<<endl;
	cout<<separador<<endl;
	while(entrada>>nombre>>paterno>>materno>>edad>>nota){
		orden++;
		cout<<left<<setw(5)<<orden<<setw(12)<<nombre<<setw(12)<<paterno<<setw(12)<<materno<<setw(6)<<edad<<setw(6)<<nota<<endl;
	}
	cout<<separador<<endl;
	entrada.close();
	return 0;
}