#include <iostream>
using namespace std;
int main(){
	int A[50],n,i,j,opcion;
	cout<<"\n Ingrese el numero de datos a ingresar"<<endl;
	cin>>n;
	for(i=0;i<n;i++){
		cout<<"\n Ingrese el dato: ["<<i<<"] :";
		cin>>A[i];
	}
	cout<<"\n Los datos a ingresar son: "<<endl;
	for(i=0;i<n;i++)
		cout<<A[i]<<" ";
	cout<<"\n Ingrese el dato que de desea buscar: ";cin>>opcion;
	for(i=0;i<n;i++){
		if(opcion == A[i]){
			cout<<"Dato encontrado"<<"\nIndice: "<<i<<"\nIteracion: "<<i+1;
			j=1;
	}
	}
		if(j == 0)
		cout<<"\n Dato no encontrado";

	return 0;
}