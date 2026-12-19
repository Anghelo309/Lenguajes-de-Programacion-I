#include<iostream>
#include<fstream>
using namespace std;
int main(){
	ofstream salida("datos.txt",ios::app);
	if (!salida){
		cout<<"Error";
		return 1;
	}
	salida << "maycolcito quiere tenis si"<<endl;
	salida.close();
}