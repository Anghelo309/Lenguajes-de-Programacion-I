#include<iostream>
#include<string>
#include<algorithm>
using namespace std;
int main (){
	char saludo[5]={'H','o','l','a','\0'};
	char saludo2[]="Hola";
	cout<<saludo<<endl;
	cout<<saludo2<<endl;
	cout<<"tamaño en memeoria "<<sizeof(saludo2)<<endl;
	for(int i=0;saludo2[i]!='\0';i++)
		cout<<"Casilla "<< i << " : "<<saludo2[i]<<endl;
}