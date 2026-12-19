#include<iostream>
#include<fstream>
using namespace std;
int main(){
	ofstream salida("notas.txt");
	if (!salida){
		cout<<"No se puede crear archivo"<<endl;
		return 1;
	}
	salida << "Angel"<<endl;
	salida << "Gustavo"<<endl;
	salida << "Maycol"<<endl;
	salida.close();
	//leer el archivo linea por linea
	ifstream entrada("notas.txt");
	if (!entrada){
		cout<<"No se pudo abrir este archivo"<<endl;
		return 1;
	}
	string linea;
	int numlin = 0;
	while(getline(entrada, linea)){
	numlin++;
	cout<<"Linea"<<numlin<<" : "<<linea<<endl;
}
	entrada.close();
	ofstream agregar("notas.txt",ios::app);
	agregar<<"Pepe pepon pepito pepita pepona pepasa"<<endl;
	agregar.close();
	return 0;
}