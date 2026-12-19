#include<iostream>
#include<fstream>
using namespace std;
int main(){
	//leer el archivo linea por linea
	ifstream entrada("datos.txt");
	string linea;
	if (!entrada){
		cout<<"Error";
		return 1;
	}
	while(getline(entrada, linea))
	cout<<linea<<endl;
	entrada.close();
}