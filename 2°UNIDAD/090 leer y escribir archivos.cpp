#include<iostream>
#include<fstream>
using namespace std;
int main(){
	//crear un archivo
	ofstream salida("datos.txt");
	if (!salida){
		cout<<"Error";
		return 1;
	}
	salida << "Hola mundo"<<endl;
	salida.close();
}